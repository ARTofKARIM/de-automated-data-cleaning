"""Tests for data cleaning pipeline."""
import unittest
import pandas as pd
import numpy as np
from src.missing_handler import MissingHandler
from src.outlier_handler import OutlierHandler
from src.deduplicator import Deduplicator

class TestMissingHandler(unittest.TestCase):
    def test_auto_fill(self):
        df = pd.DataFrame({"a": [1.0, np.nan, 3.0], "b": ["x", None, "z"]})
        mh = MissingHandler(strategy="auto")
        result = mh.handle(df)
        self.assertFalse(result.isnull().any().any())

class TestOutlierHandler(unittest.TestCase):
    def test_detect_iqr(self):
        oh = OutlierHandler(method="iqr")
        s = pd.Series([1, 2, 3, 4, 5, 100])
        mask = oh.detect_iqr(s)
        self.assertTrue(mask.iloc[-1])

class TestDeduplicator(unittest.TestCase):
    def test_remove_duplicates(self):
        df = pd.DataFrame({"a": [1, 1, 2], "b": [3, 3, 4]})
        dd = Deduplicator()
        result = dd.remove_exact_duplicates(df)
        self.assertEqual(len(result), 2)

if __name__ == "__main__":
    unittest.main()
