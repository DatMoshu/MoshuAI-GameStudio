"""A local game experiment queue. Python 3.10+ and the standard library."""
import argparse
import json
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS work(
    id INTEGER PRIMARY KEY, rank INTEGER NOT NULL, title TEXT NOT NULL,
    intent TEXT NOT NULL, criterion TEXT NOT NULL, state TEXT NOT NULL, worker TEXT, attempt INTEGER DEFAULT 0,
    revision TEXT, build TEXT, probe TEXT, observed TEXT, decision TEXT
);
CREATE TABLE IF NOT EXISTS history(
    seq INTEGER PRIMARY KEY, moment TEXT DEFAULT CURRENT_TIMESTAMP,
    event TEXT, snapshot TEXT
);
"""


def connect(path):
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    return db


def text(value):
    value = value.strip()
    if not value or any(not x.isprintable() for x in value):
        raise ValueError("Use a nonempty single line of text")
    return value


def run(db, argv):
    parser = argparse.ArgumentParser(prog="studio.py")
    commands = parser.add_subparsers(dest="action", required=True)
    add = commands.add_parser("add")
    add.add_argument("title", type=text)
    add.add_argument("--intent", type=text, default=None)
    add.add_argument("--test", type=text, help="State the retest or stop condition before work starts")
    add.add_argument("--later", action="store_true")
    commands.add_parser("list")
    commands.add_parser("history")
    commands.add_parser("candidate").add_argument("id", type=int)
    commands.add_parser("claim").add_argument("worker", type=text)
    for op in ("first", "ready", "later", "check", "observe", "decide", "recover"):
        p = commands.add_parser(op)
        p.add_argument("id", type=int)
        if op in ("check", "observe", "decide", "recover"):
            p.add_argument("attempt", type=int)
        if op == "check":
            p.add_argument("worker", type=text)
            p.add_argument("revision", type=text)
            p.add_argument("build", type=text)
            p.add_argument("probe", type=text)
        if op == "observe":
            p.add_argument("observation", type=text)
        if op == "decide":
            p.add_argument("choice", choices=["keep", "revise", "cut"])
        if op in ("recover", "decide"):
            p.add_argument("reason", type=text)
    args = parser.parse_args(argv)
    op = args.action
    with db:
        db.execute("BEGIN IMMEDIATE")
        if op == "list":
            return [dict(r) for r in db.execute("SELECT * FROM work ORDER BY rank,id")]
        if op == "history":
            return [dict(seq=r[0], time=r[1], event=r[2], task=json.loads(r[3]))
                    for r in db.execute("SELECT * FROM history ORDER BY seq")]
        if op == "add":
            task = db.execute("""
                INSERT INTO work(rank,title,intent,criterion,state)
                SELECT coalesce(max(rank),0)+1,?,?,?,? FROM work
                """, (args.title, args.intent or "", args.test or "", "later" if args.later else "ready")).lastrowid
        elif op == "claim":
            # Read and take the current first row under one lock, even after a reorder.
            if db.execute("SELECT 1 FROM work WHERE state IN ('working','review')").fetchone():
                return {"idle": "Finish or resolve the current experiment first"}
            row = db.execute("SELECT id FROM work WHERE state='ready' ORDER BY rank,id LIMIT 1").fetchone()
            if row is None:
                return {"idle": "No ready work"}
            task = row[0]
            db.execute("""UPDATE work SET state='working', worker=?, attempt=attempt+1,
                       revision=NULL,build=NULL,probe=NULL,observed=NULL,decision=NULL WHERE id=?""",
                       (args.worker, task))
        else:
            task = args.id
            row = db.execute("SELECT * FROM work WHERE id=?", (task,)).fetchone()
            if row is None:
                raise ValueError("Unknown task")
            if op == "candidate":
                if row["state"] != "kept":
                    raise ValueError("Only a kept experiment can be exported")
                return dict(row)
            if getattr(args, "attempt", row["attempt"]) != row["attempt"]:
                raise ValueError("Stale attempt. Read the current board.")
            if op in ("first", "ready", "later"):
                if row["state"] not in ("ready", "later"):
                    raise ValueError("Only waiting items can move")
                if op == "first":
                    db.execute("UPDATE work SET rank=(SELECT min(rank)-1 FROM work) WHERE id=?", (task,))
                else:
                    db.execute("UPDATE work SET state=? WHERE id=?", (op, task))
            elif op == "check" and row["state"] == "working" and args.worker == row["worker"]:
                db.execute("UPDATE work SET state='review',revision=?,build=?,probe=? WHERE id=?",
                           (args.revision, args.build, args.probe, task))
            elif op == "observe" and row["state"] == "review":
                observations = [row["observed"], args.observation]
                db.execute("UPDATE work SET observed=? WHERE id=?",
                           ("\n".join(s for s in observations if s), task))
            elif op == "decide" and row["state"] == "review":
                if args.choice == "keep" and not row["observed"]:
                    raise ValueError("Record a player observation before keeping this experiment")
                state = {"keep": "kept", "revise": "ready", "cut": "cut"}[args.choice]
                db.execute("UPDATE work SET state=?,decision=? WHERE id=?", (state, args.reason, task))
            elif op == "recover" and row["state"] == "working":
                db.execute("UPDATE work SET state='later',decision=? WHERE id=?", (args.reason, task))
            else:
                raise ValueError("Check the task state, attempt number and worker")
        snapshot = dict(db.execute("SELECT * FROM work WHERE id=?", (task,)).fetchone())
        db.execute("INSERT INTO history(event,snapshot) VALUES(?,?)", (op, json.dumps(snapshot)))
        return snapshot


def demo():
    db = connect(":memory:")
    print("Practice only. All results below are fictional.")
    for cmd in [
        ["add", "Polish the bell animation", "--later"],
        ["add", "Pulse the lantern", "--intent", "Can a courier see the last safe crossing?",
         "--test", "Revise if the cart hides the lamp before the decision."],
        ["claim", "maker"],
        ["check", "2", "1", "maker", "sample-3", "sample-build", "Timer repeats after restart"],
        ["observe", "2", "1", "Courier waited at the gate and missed the light behind the cart."],
        ["decide", "2", "1", "revise", "Move the cue above the cart and retest."],
    ]:
        print(cmd[0], json.dumps(run(db, cmd)))
    db.close()


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["demo"]:
        demo()
    else:
        folder = Path(".studio")
        folder.mkdir(exist_ok=True)
        connection = connect(folder / "board.sqlite")
        try:
            print(json.dumps(run(connection, sys.argv[1:]), indent=2))
        except (sqlite3.Error, ValueError) as exc:
            raise SystemExit(str(exc))
        finally:
            connection.close()
