import pandas as pd
from pathlib import Path

import sys
sys.path.append("../")
DATA_PATH = "data/raw/homenest_reviews.csv"


def load_reviews():
    print("Loading Reviews")
    path = Path(DATA_PATH)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found at {DATA_PATH}")

    df = pd.read_csv(path)

    print("Dataset loaded successfully")
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")

    return df