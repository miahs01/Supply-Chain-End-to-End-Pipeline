import pandas as pd
import random
import os
from datetime import datetime, timedelta
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

load_dotenv()

def generate_data(n=1000):
    statuses = ["IN_TRANSIT", "DELIVERED", "DELAYED", "AT_PORT"]
    locations = ["UK", "DE", "FR", "NL", "CN", "JP"]
    
    data = []
    for i in range(n):
        data.append({
            "shipment_id": f"SHP-{i:04d}",
            "location": random.choice(locations),
            "status": random.choice(statuses),
            "vessel": f"VESSEL-{random.randint(1, 20)}",
            "timestamp": datetime.now() - timedelta(hours=random.randint(0, 720)),
            "weight_kg": round(random.uniform(100, 5000), 2)
        })
    return pd.DataFrame(data)

df = generate_data()
df.to_csv("bronze.csv", index=False)

# Upload to ADLS
client = BlobServiceClient.from_connection_string(os.getenv("AZURE_STORAGE_CONNECTION_STRING"))
with open("bronze.csv", "rb") as f:
    client.get_blob_client("bronze", "shipments/bronze.csv").upload_blob(f, overwrite=True)