from src.ingestion.save_raw import save_raw
from src.processing.clean_data import clean_data
from src.processing.aggregate import aggregate

def run_pipeline():
    try:
        save_raw()
        clean_data()
        aggregate()
    except Exception as e:
        print(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()