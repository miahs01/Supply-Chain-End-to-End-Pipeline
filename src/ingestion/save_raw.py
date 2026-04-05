from src.ingestion.generate_data import generate_data
from src.utils.config import DATA_PATH
from src.utils.logger import get_logger
import os

def save_raw():
    logger = get_logger()
    logger.info("Saving raw data...")
    df=generate_data()
    path = os.path.join(DATA_PATH,"bronze.csv")
    df.to_csv(path,index=False)
    logger.info(f"Raw data saved to {path}")

if __name__ == "__main__":
    save_raw()