import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("dopamine_logs.json")

def save_event(event: str, classification: str):
    log = {
        "event": event,
        "classification": classification,
        "timestamp": datetime.now().isoformat()
    }
    logs = load_logs()
    logs.append(log)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2)

def load_logs():
    if not LOG_FILE.exists():
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
