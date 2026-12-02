import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sentence_transformers_search as m
class T(unittest.TestCase):
    def test_nearest(self):
        index = m.Index()
        index.add("refunds take five days")
        index.add("cats sleep in warm chairs")
        self.assertIn("refunds", index.search("refund days"))
    def test_short(self):
        with self.assertRaises(ValueError):
            m.Index().add("Hello")
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.Index().search("refund days")
