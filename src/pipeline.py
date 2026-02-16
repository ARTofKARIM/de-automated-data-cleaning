"""Automated cleaning pipeline."""
import yaml
import pandas as pd
from src.missing_handler import MissingHandler
from src.outlier_handler import OutlierHandler
from src.deduplicator import Deduplicator
from src.type_corrector import TypeCorrector
from src.string_cleaner import StringCleaner

class CleaningPipeline:
    def __init__(self, config_path="config/config.yaml"):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)["cleaning"]
        self.report = {}

    def run(self, df):
        original_shape = df.shape
        print(f"Input: {df.shape}")
        # Type correction
        tc = TypeCorrector()
        df = tc.infer_and_correct(df)
        self.report["type_corrections"] = tc.corrections
        # String cleaning
        sc_cfg = self.config.get("string_cleaning", {})
        sc = StringCleaner(sc_cfg.get("strip_whitespace", True), sc_cfg.get("lowercase", False), sc_cfg.get("remove_special_chars", False))
        df = sc.clean(df)
        # Missing values
        mh = MissingHandler(self.config["missing_values"]["strategy"], self.config["missing_values"]["threshold"])
        self.report["missing_before"] = mh.analyze(df)
        df = mh.handle(df)
        # Duplicates
        if self.config.get("duplicates", {}).get("check", True):
            dd = Deduplicator()
            df = dd.remove_exact_duplicates(df)
        # Outliers
        oh = OutlierHandler(self.config["outliers"]["method"], self.config["outliers"]["factor"])
        self.report["outliers"] = oh.detect(df)
        df = oh.handle(df)
        self.report["final_shape"] = df.shape
        self.report["rows_removed"] = original_shape[0] - df.shape[0]
        print(f"Output: {df.shape} ({self.report['rows_removed']} rows removed)")
        return df

    def get_report(self):
        return self.report
