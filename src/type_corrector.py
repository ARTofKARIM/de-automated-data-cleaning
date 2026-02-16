"""Automatic data type inference and correction."""
import pandas as pd
import numpy as np

class TypeCorrector:
    def __init__(self):
        self.corrections = {}

    def infer_and_correct(self, df):
        df = df.copy()
        for col in df.columns:
            original_type = str(df[col].dtype)
            if df[col].dtype == "object":
                # Try numeric
                numeric = pd.to_numeric(df[col], errors="coerce")
                if numeric.notna().mean() > 0.8:
                    df[col] = numeric
                    self.corrections[col] = f"{original_type} -> {df[col].dtype}"
                    continue
                # Try datetime
                try:
                    dt = pd.to_datetime(df[col], errors="coerce", infer_datetime_format=True)
                    if dt.notna().mean() > 0.8:
                        df[col] = dt
                        self.corrections[col] = f"{original_type} -> datetime"
                        continue
                except Exception:
                    pass
                # Try boolean
                unique = df[col].dropna().str.lower().unique()
                if set(unique).issubset({"true", "false", "yes", "no", "0", "1"}):
                    df[col] = df[col].str.lower().map({"true": True, "false": False, "yes": True, "no": False, "1": True, "0": False})
                    self.corrections[col] = f"{original_type} -> bool"
        if self.corrections:
            print(f"Type corrections: {self.corrections}")
        return df
