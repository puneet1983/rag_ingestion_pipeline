# ingestion/vector_store/qdrant_store.py
from qdrant_client.models import VectorParams, Distance

class QdrantVectorStore:
    def __init__(
        self,
        client,
        collection_name: str,
        distance: str = "cosine"
    ):
        self.client = client
        self.collection_name = collection_name

        if not self.client.collection_exists(collection_name):
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(
                    distance=Distance.COSINE if distance == "cosine" else Distance.DOT
                )
            )

    def upsert(self, vectors, metadatas, ids):
        from qdrant_client.models import PointStruct

        points = [
            PointStruct(
                id=ids[i],
                vector=vectors[i],
                payload=metadatas[i]
            )
            for i in range(len(vectors))
        ]

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search(self, query_vector, top_k=5):
        return self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=top_k
        )
