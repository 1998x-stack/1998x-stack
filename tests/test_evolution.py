import unittest
from scripts.evolution import summarize,changes,evidence
class EvolutionTests(unittest.TestCase):
    def test_changes(self):
        a=summarize([dict(name="a",pushed_at="1",archived=False),dict(name="b")])
        b=summarize([dict(name="a",pushed_at="2",archived=True),dict(name="c")])
        self.assertEqual(changes(a,b),dict(added=["c"],no_longer_listed=["b"],push_changed=["a"],newly_archived=["a"]))
    def test_unknown(self):
        self.assertEqual(evidence({})["observed"],0)
        self.assertIsNone(evidence({})["signals"]["test_mentions"])
    def test_coverage(self):
        self.assertEqual(evidence({"evidence":{"test_mentions":True,"ci_mentions":False}})["observed"],2)
    def test_counts(self):
        self.assertEqual(summarize([dict(name="a")])["categories"],{"Unknown":1})
