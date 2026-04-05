import pandas as pd
from src.utils.config import DATA_PATH
import os

def clean_data():
    path = os.path.join(DATA_PATH, "bronze.csv")
    df = pd.read_csv(path)

    df = df.drop_duplicates()
    df = df.dropna()

    output = os.path.join(DATA_PATH, "silver.csv")
    df.to_csv(output, index=False)

if __name__ == "__main__":
    clean_data()