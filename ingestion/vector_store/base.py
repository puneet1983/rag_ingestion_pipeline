from abc import ABC, abstractmethod
from typing import List, Dict

class VectorStore(ABC):

    @abstractmethod
    def ensure_collection(self):
        pass

    @abstractmethod
    def upsert(self, embeddings: List[List[float]], metadatas: List[Dict]):
        pass

    @abstractmethod
    def deactivate_document_version(self, doc_id: str, version: str):
        pass
