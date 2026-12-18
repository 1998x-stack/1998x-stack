import unittest
from scripts.profile_activity import generate,recent,panel
class ProfileTests(unittest.TestCase):
    def test_recent(self):
        self.assertEqual([r["name"] for r in recent([{"name":"a","pushed_at":"2026-01-01"},{"name":"b","pushed_at":"2026-02-01"},{"name":"1998x-stack","pushed_at":"2026-03-01"}])],["b","a"])
    def test_escape(self):
        self.assertIn("&lt;",panel("<","",[]))
    def test_private(self):
        with self.assertRaises(ValueError):generate({"repositories":[{"name":"a","private":True}]})
    def test_missing(self):
        result=generate({"repositories":[{"name":"a","html_url":"https://github.com/1998x-stack/a"}]})
        self.assertIn("Push metadata not available",result["recent-research.svg"])
