"""Write the carrier feature history in Feast's local file format."""

import argparse
from pathlib import Path

import pandas as pd

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("history", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    history = pd.read_csv(args.history)
    history["available_time"] = pd.to_datetime(history["available_time"], utc=True)
    args.output.parent.mkdir(exist_ok=True, parents=True)
    history.to_parquet(args.output, index=False)
