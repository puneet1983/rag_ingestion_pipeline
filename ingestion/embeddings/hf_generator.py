from sentence_transformers import SentenceTransformer
from ingestion.embeddings.base import BaseEmbeddingGenerator

class HFEmbeddingGenerator(BaseEmbeddingGenerator):

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def generate(self, texts):
        """
        texts: List[str]
        returns: List[List[float]]
        """
        return self.model.encode(
            texts,
            normalize_embeddings=True,
            convert_to_numpy=True
        ).tolist()
