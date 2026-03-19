from sentence_transformers import SentenceTransformer
from config import settings
import numpy as np


class EmbeddingsService:
    def __init__(self):
        self.model = SentenceTransformer(settings.embeddings_model)

    def encode(self, text: str) -> np.ndarray:
        """Превращает один текст в вектор"""
        return self.model.encode(text)

    def encode_batch(self, texts: list[str]) -> np.ndarray:
        """Превращает список текстов в матрицу векторов"""
        return self.model.encode(texts)
