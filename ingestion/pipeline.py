from pathlib import Path
from ingestion.stages.metadata_extraction import extract_metadata
from ingestion.stages.chunking import chunk_document, chunk_text
from ingestion.stages.embedding_ingestion import embed_chunks_and_store
from ingestion.parsing.pdf_parser import extract_text
from utils.text_cleaner import clean_text, clean_pages

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "document-ingestion" /"data" / "documents" / "pdf"

def run_ingestion():
    for pdf in DATA_DIR.glob("*.pdf"):
        try:
            processed, doc_id, version, file_name = extract_metadata(str(pdf))
        except Exception as e:
            print(f"Error extracting metadata from {pdf}: {e}")
            raise

        if not processed:
            continue
        pages = extract_text(str(pdf))
        cleand_pages = clean_pages(pages)
        # chunks = chunk_document(str(pdf))
        chunks = chunk_text(cleand_pages)
        print(f"[CHUNKED] {pdf.name} -> {len(chunks)} chunks")
        collection_name = file_name.split(".")[0]
        # After chunking
        embed_chunks_and_store(
            chunks=chunks,
            doc_id=doc_id,
            version=version,
            policy_type=None,
            collection_name=collection_name,
            previous_version=None
        )

