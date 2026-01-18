from ingestion.parsing.pdf_parser import extract_text
from ingestion.chunking.text_chunker import chunk_text

def chunk_document(pdf_path: str):
    pages = extract_text(pdf_path)
    chunks = []
    for page in pages:
        page_chunks = chunk_text(page["text"])
        chunks.extend(page_chunks)
    return chunks

def chunk_text(pages: list):
    chunks = []
    for page in pages:
        # page_chunks = chunk_text(pages)
        chunks.extend(pages)
    return chunks
