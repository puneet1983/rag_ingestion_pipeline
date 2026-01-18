from ingestion.embeddings.embedding_generator import EmbeddingGenerator
from ingestion.vector_store.factory import get_vector_store


VECTOR_DB_CONFIG = {
    "type": "qdrant",
    "path": "ingestion/qdrant_data",
    "collection": "hr_policy_chunks"

}

def embed_chunks_and_store(
    chunks: list,
    doc_id: str,
    version: str,
    policy_type: str,
    collection_name: str,
    previous_version: str | None = None
):
    if not chunks:
        return

    VECTOR_DB_CONFIG["collection"] = collection_name
    print(VECTOR_DB_CONFIG)
    try:
        vector_store = get_vector_store(VECTOR_DB_CONFIG)
    except Exception as e:
        print(f"Get Vector Store failing for table:{collection_name} ")
        raise
    # 1️⃣ Deactivate old version vectors
    if previous_version:
        vector_store.deactivate_document_version(doc_id, previous_version)

    # 2️⃣ Generate embeddings
    texts, metadatas = [], []

    for idx, chunk in enumerate(chunks):
        texts.append(chunk)
        metadatas.append({
            "doc_id": doc_id,
            "version": version,
            "policy_type": policy_type,
            "chunk_id": f"{doc_id}_{version}_c{idx}",
            # "section": chunk.get("section"),
            # "page": chunk.get("page"),
            "status": "ACTIVE"
        })

    embeddings = EmbeddingGenerator().generate(texts)

    # 3️⃣ Store new version vectors
    try:
        vector_store.upsert(embeddings, metadatas)
    except Exception as e:
        print(f"Failed with Error {e}")
        raise