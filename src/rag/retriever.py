import numpy as np
from sentence_transformers import SentenceTransformer

from src.vectorstore.faiss_store import FaissVectorStore


VECTOR_PATH = "data/vector_store"


class ReviewRetriever:

    def __init__(self):

        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

        self.store = FaissVectorStore(dim=384)
        self.store.load(VECTOR_PATH)

    def retrieve(self, query, k=5):

        query_embedding = self.embedder.encode([query])

        results = self.store.search(np.array(query_embedding), k=k)

        return results