import json
from pathlib import Path

STATE_FILE = Path("ingestion/state/document_state.json")

def load_state():
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not STATE_FILE.exists():
        STATE_FILE.write_text("{}")
    return json.loads(STATE_FILE.read_text())

def save_state(state: dict):
    STATE_FILE.write_text(json.dumps(state, indent=2))
