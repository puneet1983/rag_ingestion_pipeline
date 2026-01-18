from qdrant_client import QdrantClient
from ingestion.vector_store.qdrant_store import QdrantVectorStore



def get_vector_store(config: dict):
    store_type = config.get("type")

    if store_type == "qdrant":
        client = QdrantClient(path=config["path"])
        return QdrantVectorStore(
            client=client,
            collection_name=config["collection"],
            distance=config.get("distance", "Cosine")
        )

    raise ValueError(f"Unsupported vector store: {store_type}")


# def get_vector_store(config: dict):
#     store_type = config.get("type")
#
#     if store_type == "qdrant":
#         client = QdrantClient(path=config["path"])
#         return QdrantVectorStore(
#             client=client,
#             collection_name=config["collection"],
#             distance="cosine"
#             # vector_size=config["vector_size"],
#             # distance=config["distance"]
#         )
#
#     raise ValueError(f"Unsupported vector store: {store_type}")




