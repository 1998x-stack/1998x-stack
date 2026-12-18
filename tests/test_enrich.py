import unittest
from scripts.enrich import extract, related
class TestEnrichment(unittest.TestCase):
    def test_evidence(self):
        e=extract("pytest -q; benchmark; not production-ready")
        self.assertTrue(e["test_mentions"])
        self.assertTrue(e["benchmark_mentions"])
        self.assertTrue(e["limitation_mentions"])
        self.assertFalse(e["ci_mentions"])
    def test_no_evidence(self):
        self.assertFalse(extract("hello")["test_mentions"])
    def test_graph(self):
        rows=[dict(name="a",tags=["agent","memory"]),dict(name="b",tags=["agent","memory"]),dict(name="c",tags=["agent"]),dict(name="d",tags=[])]
        g=related(rows)
        self.assertEqual(g["a"][0]["name"],"b")
        self.assertEqual(g["a"][0]["score"],1)
        self.assertEqual(g["d"],[])
        self.assertNotIn("a",[x["name"] for x in g["a"]])
    def test_limit(self):
        rows=[dict(name=str(i),tags=["agent"]) for i in range(10)]
        self.assertTrue(all(len(v)==3 for v in related(rows,3).values()))
