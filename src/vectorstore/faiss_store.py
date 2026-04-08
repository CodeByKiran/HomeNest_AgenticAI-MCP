import faiss
import numpy as np
import pickle


class FaissVectorStore:

    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.documents = []

    def add_documents(self, embeddings, docs):

        self.index.add(np.array(embeddings))
        self.documents.extend(docs)

    def save(self, path):

        faiss.write_index(self.index, f"{path}/index.faiss")

        with open(f"{path}/docs.pkl", "wb") as f:
            pickle.dump(self.documents, f)

    def load(self, path):

        self.index = faiss.read_index(f"{path}/index.faiss")

        with open(f"{path}/docs.pkl", "rb") as f:
            self.documents = pickle.load(f)

    def search(self, query_embedding, k=5):

        distances, indices = self.index.search(query_embedding, k)

        results = [self.documents[i] for i in indices[0]]

        return results