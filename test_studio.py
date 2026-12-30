import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from studio import connect, run


class StudioTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "board.db"
        self.db = connect(self.path)
        self.addCleanup(self.db.close)
        self.cmd("add", "bell")
        self.cmd("add", "light", "--test", "Must be visible above the cart")

    def cmd(self, *args):
        return run(self.db, list(args))

    def test_current_rank_and_park(self):
        self.cmd("first", "2")
        claim = self.cmd("claim", "sam")
        self.assertEqual(claim["id"], 2)
        self.assertEqual(claim["criterion"], "Must be visible above the cart")
        self.assertIn("idle", self.cmd("claim", "jo"))
        self.cmd("recover", "2", "1", "Branch saved")
        self.assertEqual(self.cmd("claim", "jo")["id"], 1)

    def test_racing_agents(self):
        both = Barrier(2)

        def worker(name):
            db = connect(self.path)
            try:
                both.wait(timeout=5)
                return run(db, ["claim", name])
            finally:
                db.close()

        with ThreadPoolExecutor(2) as pool:
            replies = list(pool.map(worker, ["sam", "jo"]))
        self.assertEqual(sum("idle" in r for r in replies), 1)
        self.assertEqual(sum(r.get("id") == 1 for r in replies), 1)

    def test_superseded_attempt(self):
        self.cmd("claim", "sam")
        self.cmd("recover", "1", "1", "Recovered patch")
        self.cmd("ready", "1")
        self.cmd("claim", "sam")
        with self.assertRaises(ValueError):
            self.cmd("check", "1", "1", "sam", "abc", "old", "old result")
        with self.assertRaises(ValueError):
            self.cmd("check", "1", "2", "jo", "abc", "different", "result")
        self.assertEqual(self.cmd("list")[0]["state"], "working")

    def test_observations_and_audit(self):
        self.cmd("claim", "sam")
        self.cmd("check", "1", "1", "sam", "abc", "A", "timer passed")
        with self.assertRaises(ValueError):
            self.cmd("decide", "1", "1", "keep", "untested")
        self.assertIn("idle", self.cmd("claim", "jo"))
        self.cmd("observe", "1", "1", "missed light")
        self.cmd("decide", "1", "1", "revise", "adjust")
        retry = self.cmd("claim", "sam")
        self.assertIsNone(retry["observed"])
        self.assertEqual(self.cmd("history")[-2]["task"]["observed"], "missed light")
        self.cmd("check", "1", "2", "sam", "xyz", "B", "reset passed")
        self.cmd("observe", "1", "2", "waited")
        self.assertEqual(self.cmd("observe", "1", "2", "dashed")["observed"], "waited\ndashed")
        self.assertEqual(self.cmd("decide", "1", "2", "keep", "read cue")["state"], "kept")

        from verify import check
        kept = self.cmd("candidate", "1")
        receipt = dict(id=1, attempt=2, revision="xyz", build="B", reviewer="alex", result="pass")
        self.assertEqual(check(kept, receipt), [])
        self.assertTrue(check(kept, dict(receipt, result="fail")))

    def test_cut_and_later(self):
        self.cmd("later", "2")
        self.cmd("claim", "sam")
        self.cmd("check", "1", "1", "sam", "abc", "a", "timing failed")
        self.cmd("decide", "1", "1", "cut", "too costly")
        self.assertIn("idle", self.cmd("claim", "sam"))
        with self.assertRaises(ValueError):
            self.cmd("first", "1")


if __name__ == "__main__":
    unittest.main()
