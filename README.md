# Automated Data Cleaning Pipeline

An intelligent data cleaning pipeline that automatically handles missing values, outliers, duplicates, type inference, and string normalization.

## Architecture
```
de-automated-data-cleaning/
├── src/
│   ├── missing_handler.py   # Auto-strategy missing value imputation
│   ├── outlier_handler.py   # IQR/Z-score outlier detection
│   ├── deduplicator.py      # Exact and fuzzy duplicate detection
│   ├── type_corrector.py    # Automatic type inference
│   ├── string_cleaner.py    # String normalization
│   └── pipeline.py          # Full cleaning orchestrator
├── config/config.yaml
├── tests/test_cleaning.py
└── main.py
```
## Installation
```bash
git clone https://github.com/mouachiqab/de-automated-data-cleaning.git
cd de-automated-data-cleaning && pip install -r requirements.txt
python main.py --input data/dirty.csv --output data/clean.csv
```
## Technologies
- Python 3.9+, pandas, scikit-learn, fuzzywuzzy, loguru











