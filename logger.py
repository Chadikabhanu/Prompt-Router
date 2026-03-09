import json
from datetime import datetime

LOG_FILE = "route_log.jsonl"

def log_route(user_message: str, intent: dict, final_response: str):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "user_message": user_message,
        "intent": intent.get("intent"),
        "confidence": intent.get("confidence"),
        "final_response": final_response
    }
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")