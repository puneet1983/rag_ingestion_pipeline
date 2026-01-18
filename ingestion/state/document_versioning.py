from datetime import datetime
from ingestion.state.state_manager import load_state, save_state
from ingestion.change_detection.checksum import calculate_checksum

def update_document_state(file_path, file_name, doc_id, version, policy_type):
    state = load_state()
    checksum = calculate_checksum(file_path)
    ts = datetime.utcnow().isoformat() + "Z"

    if doc_id not in state:
        state[doc_id] = {
            "document_name": doc_id.replace("_", " ").title(),
            "policy_type": policy_type,
            "current_version": None,
            "versions": {}
        }

    for v in state[doc_id]["versions"].values():
        if v["checksum"] == checksum:
            print(f"[DUPLICATE] {file_name}")
            return False

    for v in state[doc_id]["versions"].values():
        if v["status"] == "ACTIVE":
            v["status"] = "INACTIVE"

    state[doc_id]["versions"][version] = {
        "checksum": checksum,
        "file_name": file_name,
        "ingested_at": ts,
        "status": "ACTIVE"
    }
    state[doc_id]["current_version"] = version
    save_state(state)
    print(f"[VERSION UPDATED] {doc_id} -> {version}")
    return True
