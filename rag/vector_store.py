import faiss
import numpy as np
import json
import os
from config import settings
from rag.embeddings import EmbeddingsService


class VectorStore:
    def __init__(self):
        self.embeddings = EmbeddingsService()
        self.index = None
        self.documents = []   # тексты чанков
        self.metadata = []    # источники: {"source": "doc.md", "chunk_id": 0}
        self.index_path = settings.faiss_index_path

    def add_documents(self, texts: list[str], source: str = "unknown"):
        """Добавляет тексты с указанием источника"""
        vectors = self.embeddings.encode_batch(texts)
        vectors = np.array(vectors, dtype=np.float32)
        faiss.normalize_L2(vectors)

        if self.index is None:
            dim = vectors.shape[1]
            self.index = faiss.IndexFlatIP(dim)

        start_id = len(self.documents)
        self.index.add(vectors)
        self.documents.extend(texts)
        for i, _ in enumerate(texts):
            self.metadata.append({"source": source, "chunk_id": start_id + i})

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        """Возвращает список: {text, source, chunk_id}"""
        if self.index is None or len(self.documents) == 0:
            return []

        vector = self.embeddings.encode(query)
        vector = np.array([vector], dtype=np.float32)
        faiss.normalize_L2(vector)

        _, indices = self.index.search(vector, top_k)

        results = []
        for i in indices[0]:
            if i < len(self.documents):
                results.append({
                    "text": self.documents[i],
                    "source": self.metadata[i]["source"],
                    "chunk_id": self.metadata[i]["chunk_id"],
                })
        return results

    def save(self):
        os.makedirs(self.index_path, exist_ok=True)
        faiss.write_index(self.index, f"{self.index_path}/index.faiss")
        with open(f"{self.index_path}/documents.json", "w", encoding="utf-8") as f:
            json.dump({"documents": self.documents, "metadata": self.metadata}, f, ensure_ascii=False)

    def load(self):
        index_file = f"{self.index_path}/index.faiss"
        docs_file = f"{self.index_path}/documents.json"

        if os.path.exists(index_file) and os.path.exists(docs_file):
            self.index = faiss.read_index(index_file)
            with open(docs_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                # поддержка старого формата (список) и нового (словарь)
                if isinstance(data, list):
                    self.documents = data
                    self.metadata = [{"source": "unknown", "chunk_id": i} for i in range(len(data))]
                else:
                    self.documents = data["documents"]
                    self.metadata = data["metadata"]
            return True
        return False
