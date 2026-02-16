"""Outlier detection and handling."""
import numpy as np
import pandas as pd

class OutlierHandler:
    def __init__(self, method="iqr", factor=1.5):
        self.method = method
        self.factor = factor

    def detect_iqr(self, series):
        Q1, Q3 = series.quantile(0.25), series.quantile(0.75)
        IQR = Q3 - Q1
        lower, upper = Q1 - self.factor * IQR, Q3 + self.factor * IQR
        return (series < lower) | (series > upper)

    def detect_zscore(self, series, threshold=3):
        z = np.abs((series - series.mean()) / (series.std() + 1e-8))
        return z > threshold

    def detect(self, df):
        outliers = {}
        for col in df.select_dtypes(include=[np.number]).columns:
            if self.method == "iqr":
                mask = self.detect_iqr(df[col])
            else:
                mask = self.detect_zscore(df[col])
            if mask.sum() > 0:
                outliers[col] = {"count": int(mask.sum()), "pct": float(mask.mean())}
        return outliers

    def handle(self, df, action="clip"):
        df = df.copy()
        for col in df.select_dtypes(include=[np.number]).columns:
            if action == "clip":
                Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
                IQR = Q3 - Q1
                df[col] = df[col].clip(Q1 - self.factor * IQR, Q3 + self.factor * IQR)
            elif action == "remove":
                mask = ~self.detect_iqr(df[col])
                df = df[mask]
        return df
