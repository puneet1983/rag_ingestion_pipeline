from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
    VectorParams,
    Distance
)
import uuid
from ingestion.vector_store.base import VectorStore

class QdrantVectorStore(VectorStore):

    def __init__(self, client, collection_name, distance="cosine"):
        self.client = client
        self.collection_name = collection_name
        self.distance = distance

        self.ensure_collection()

    def ensure_collection(self):
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,   # equal to embedding model support dimesnion for MiniLm its 384
                    distance=self.distance
                )
            )

    def upsert(self, embeddings, metadatas):
        self.ensure_collection()

        points = [
            PointStruct(
                id=str(uuid.uuid4()),
                vector=emb,
                payload=meta
            )
            for emb, meta in zip(embeddings, metadatas)
        ]

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def deactivate_document_version(self, doc_id: str, version: str):
        """
        Soft delete: mark old vectors as INACTIVE
        """
        self.client.set_payload(
            collection_name=self.collection_name,
            payload={"status": "INACTIVE"},
            filter=Filter(
                must=[
                    FieldCondition(key="doc_id", match=MatchValue(value=doc_id)),
                    FieldCondition(key="version", match=MatchValue(value=version))
                ]
            )
        )
