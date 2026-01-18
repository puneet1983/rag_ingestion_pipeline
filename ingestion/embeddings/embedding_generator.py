from ingestion.embeddings.hf_generator import HFEmbeddingGenerator

class EmbeddingGenerator:

    def __init__(self, provider: str = "huggingface"):
        if provider == "huggingface":
            self.generator = HFEmbeddingGenerator()
        else:
            raise ValueError(f"Unsupported embedding provider: {provider}")

    def generate(self, texts):
        if not texts:
            return []
        return self.generator.generate(texts)
