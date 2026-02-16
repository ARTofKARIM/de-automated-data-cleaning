"""String column cleaning utilities."""
import re
import pandas as pd

class StringCleaner:
    def __init__(self, strip=True, lowercase=False, remove_special=False):
        self.strip = strip
        self.lowercase = lowercase
        self.remove_special = remove_special

    def clean(self, df):
        df = df.copy()
        for col in df.select_dtypes(include=["object"]).columns:
            if self.strip:
                df[col] = df[col].str.strip()
            if self.lowercase:
                df[col] = df[col].str.lower()
            if self.remove_special:
                df[col] = df[col].str.replace(r'[^\w\s]', '', regex=True)
        return df
