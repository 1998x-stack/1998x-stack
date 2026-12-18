import unittest
from scripts.analyze import classify, build
class TestEngine(unittest.TestCase):
    def row(self,name="mini-vllm",**kw):
        return dict(name=name,html_url="https://github.com/1998x-stack/"+name,**kw)
    def test_model(self):
        self.assertEqual(classify(self.row())["category"],"Model systems")
    def test_multi_label(self):
        self.assertIn("Agent systems",classify(self.row(description="agent harness"))["tags"])
    def test_unknown(self):
        self.assertEqual(classify(self.row("xyz"))["category"],"Other / unclassified")
    def test_duplicates(self):
        with self.assertRaises(ValueError): build(dict(generated_at="2026",repositories=[self.row(),self.row()]))
    def test_private(self):
        with self.assertRaises(ValueError): build(dict(generated_at="2026",repositories=[self.row(private=True)]))
    def test_empty(self):
        with self.assertRaises(ValueError): build(dict(generated_at="2026",repositories=[]))
    def test_counts(self):
        self.assertEqual(sum(build(dict(generated_at="2026",repositories=[self.row()]))["category_counts"].values()),1)
if __name__=="__main__": unittest.main()
