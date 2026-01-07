import csv
from pathlib import Path
from collections import defaultdict

LOG_FILE = Path("data/incidents.csv")

def get_summary():
    total = 0
    risk_sum = 0
    unsafe_count = 0

    with open(LOG_FILE, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += 1
            risk_sum += float(row["risk"])
            if row["unsafe_posture"] == "True":
                unsafe_count += 1

    if total == 0:
        return {
            "total_incidents": 0,
            "average_risk": 0,
            "unsafe_percentage": 0
        }

    return {
        "total_incidents": total,
        "average_risk": round(risk_sum / total, 2),
        "unsafe_percentage": round((unsafe_count / total) * 100, 2)
    }


def get_timeline():
    timeline = defaultdict(int)

    with open(LOG_FILE, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            time = row["timestamp"][:16]  # YYYY-MM-DDTHH:MM
            timeline[time] += 1

    return dict(sorted(timeline.items()))
