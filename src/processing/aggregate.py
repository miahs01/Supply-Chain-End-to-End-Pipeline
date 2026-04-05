import pandas as pd
import os
from src.utils.config import DATA_PATH

def aggregate():
    df = pd.read_csv(os.path.join(DATA_PATH, "silver.csv"))

    result = df.groupby("location").size().reset_index(name="shipment_count")

    result.to_csv(os.path.join(DATA_PATH, "gold.csv"), index=False)

if __name__ == "__main__":
    aggregate()