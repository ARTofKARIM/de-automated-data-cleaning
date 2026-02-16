"""Main entry point for automated data cleaning."""
import argparse
from src.pipeline import CleaningPipeline

def main():
    parser = argparse.ArgumentParser(description="Automated Data Cleaning")
    parser.add_argument("--input", required=True, help="Input CSV path")
    parser.add_argument("--output", help="Output CSV path")
    parser.add_argument("--config", default="config/config.yaml")
    args = parser.parse_args()

    import pandas as pd
    df = pd.read_csv(args.input)
    pipeline = CleaningPipeline(args.config)
    cleaned = pipeline.run(df)
    output = args.output or args.input.replace(".csv", "_cleaned.csv")
    cleaned.to_csv(output, index=False)
    print(f"Saved to {output}")
    report = pipeline.get_report()
    print(f"\nReport: {report}")

if __name__ == "__main__":
    main()
