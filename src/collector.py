import time
import pandas as pd
from src.data_fetcher import fetch_aircraft_data

def collect_snapshots():
    snapshots = []

    for i in range(6):
        print(f"Collecting snapshot {i + 1}/6...")

        snapshot = fetch_aircraft_data()
        snapshots.append(snapshot)

        if i < 5:
            time.sleep(10)

    all_data = pd.concat(snapshots, ignore_index=True)

    return all_data