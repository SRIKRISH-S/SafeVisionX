import csv
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("data/incidents.csv")

def log_incident(risk, distance, unsafe_posture):
    timestamp = datetime.now().isoformat(timespec="seconds")

    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            timestamp,
            risk,
            distance,
            unsafe_posture
        ])
