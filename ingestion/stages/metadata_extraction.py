from pathlib import Path
from ingestion.utils.file_parser import parse_doc_metadata
from ingestion.state.document_versioning import update_document_state

def extract_metadata(pdf_path: str, policy_type="HR"):
    file_name = Path(pdf_path).name
    doc_id, version = parse_doc_metadata(file_name)
    processed = update_document_state(
        file_path=pdf_path,
        file_name=file_name,
        doc_id=doc_id,
        version=version,
        policy_type=policy_type
    )
    return processed, doc_id, version, file_name
