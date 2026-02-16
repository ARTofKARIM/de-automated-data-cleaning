"""Duplicate and near-duplicate detection."""
import pandas as pd

class Deduplicator:
    def __init__(self, fuzzy_threshold=85):
        self.fuzzy_threshold = fuzzy_threshold

    def find_exact_duplicates(self, df, subset=None):
        dupes = df.duplicated(subset=subset, keep=False)
        return df[dupes]

    def remove_exact_duplicates(self, df, subset=None):
        before = len(df)
        df = df.drop_duplicates(subset=subset)
        removed = before - len(df)
        print(f"Removed {removed} exact duplicates")
        return df

    def find_fuzzy_duplicates(self, df, column):
        try:
            from fuzzywuzzy import fuzz
            duplicates = []
            values = df[column].dropna().unique()
            for i in range(len(values)):
                for j in range(i + 1, len(values)):
                    score = fuzz.ratio(str(values[i]), str(values[j]))
                    if score >= self.fuzzy_threshold:
                        duplicates.append({"value1": values[i], "value2": values[j], "score": score})
            return duplicates
        except ImportError:
            return []
