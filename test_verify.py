import unittest
from verify import check


class ReviewTests(unittest.TestCase):
    def setUp(self):
        identity = dict(id=1, attempt=2, revision="abc", build="test-1")
        self.c = dict(identity, worker="Maker", observed="Waited", state="kept")
        self.r = dict(identity, reviewer="Jo", result="pass")

    def test_match(self):
        self.assertEqual(check(self.c, self.r), [])

    def test_stale_or_red(self):
        for key, value in [("attempt", 1), ("id", 3), ("revision", "old"), ("build", "other"),
                           ("result", "fail"), ("reviewer", " maker "), ("id", True)]:
            with self.subTest(key=key):
                self.assertTrue(check(self.c, dict(self.r, **{key: value})))
        self.assertTrue(check({}, {}))

    def test_graybox(self):
        for path in ["./assets/coat.png", r"ASSETS\coat.png"]:
            issues = check(dict(self.c, state="review"), self.r, changed=[path])
            self.assertTrue(any("graybox" in reason for reason in issues))
        self.assertTrue(check(self.c, self.r, changed=["../bad"]))
        self.assertTrue(check(self.c, self.r, brief=b"abc", budget=2))
        self.assertTrue(check(dict(self.c, observed=None), self.r))
