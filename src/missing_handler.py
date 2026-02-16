"""Automated missing value handling."""
import pandas as pd
import numpy as np
from sklearn.impute import KNNImputer

class MissingHandler:
    def __init__(self, strategy="auto", threshold=0.5):
        self.strategy = strategy
        self.threshold = threshold
        self.fill_values = {}

    def analyze(self, df):
        missing = df.isnull().sum()
        missing_pct = missing / len(df)
        report = {"total_missing": int(missing.sum()), "columns": {}}
        for col in df.columns:
            if missing[col] > 0:
                report["columns"][col] = {"count": int(missing[col]), "pct": float(missing_pct[col])}
        return report

    def handle(self, df):
        df = df.copy()
        for col in df.columns:
            pct = df[col].isnull().mean()
            if pct > self.threshold:
                df = df.drop(columns=[col])
                print(f"Dropped {col}: {pct:.0%} missing")
                continue
            if pct == 0:
                continue
            strategy = self._auto_strategy(df[col]) if self.strategy == "auto" else self.strategy
            if strategy == "drop":
                df = df.dropna(subset=[col])
            elif strategy == "fill_mean":
                val = df[col].mean()
                df[col] = df[col].fillna(val)
                self.fill_values[col] = val
            elif strategy == "fill_median":
                val = df[col].median()
                df[col] = df[col].fillna(val)
                self.fill_values[col] = val
            elif strategy == "fill_mode":
                val = df[col].mode().iloc[0] if not df[col].mode().empty else ""
                df[col] = df[col].fillna(val)
                self.fill_values[col] = val
        return df

    def _auto_strategy(self, series):
        if pd.api.types.is_numeric_dtype(series):
            if series.skew() > 1:
                return "fill_median"
            return "fill_mean"
        return "fill_mode"
