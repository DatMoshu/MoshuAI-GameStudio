"""Advisory review of a candidate against a trusted build receipt. No files executed."""
import argparse
import json
from pathlib import Path, PurePosixPath


def check(candidate, receipt, *, changed=(), brief=b"", budget=40960):
    issues = []
    if not isinstance(candidate, dict) or not isinstance(receipt, dict):
        return ["Two JSON objects required"]
    for key in ("id", "attempt", "revision", "build"):
        value = candidate.get(key)
        if key in ("id", "attempt"):
            valid = type(value) is int and value > 0
        else:
            valid = isinstance(value, str) and bool(value.strip())
        if not valid or type(value) is not type(receipt.get(key)) or value != receipt.get(key):
            issues.append(f"Missing or mismatched {key}")
    if receipt.get("result") != "pass":
        issues.append("No passing build result")
    if candidate.get("state") != "kept" or not str(candidate.get("observed") or "").strip():
        issues.append("Missing keep decision or observation")
    maker = candidate.get("worker")
    reviewer = receipt.get("reviewer")
    if not all(isinstance(v, str) and v.strip() for v in (maker, reviewer)) or (
            maker.strip().casefold() == reviewer.strip().casefold()):
        issues.append("Missing or overlapping maker and reviewer")
    for name in changed:
        path = PurePosixPath(name.replace(chr(92), "/").casefold())
        if path.is_absolute() or ".." in path.parts or ":" in str(path):
            issues.append("Expected a project-relative path")
        elif path.parts[:1] == ("assets",) and candidate.get("state") != "kept":
            issues.append("Review the graybox before producing final assets")
    if len(brief) > budget:
        issues.append("Trim the brief or explicitly revise the byte budget")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--brief", type=Path)
    parser.add_argument("--budget", type=int, default=40960)
    parser.add_argument("--changed", nargs="*", default=[])
    args = parser.parse_args()
    problems = check(json.loads(args.candidate.read_text(encoding="utf8")),
                     json.loads(args.receipt.read_text(encoding="utf8")),
                     brief=args.brief.read_bytes() if args.brief else b"",
                     changed=args.changed, budget=args.budget)
    print(json.dumps({"issues": problems}))
    raise SystemExit(int(bool(problems)))
