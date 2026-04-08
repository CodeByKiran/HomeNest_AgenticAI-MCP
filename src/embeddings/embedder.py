from sentence_transformers import SentenceTransformer

class ReviewEmbedder:

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        print("Loading embedding model...")
        self.model = SentenceTransformer(model_name)
        print("Model loaded.")

    def embed_documents(self, texts):
        print("Creating document embeddings...")
        embeddings = self.model.encode(texts, show_progress_bar=True)
        return embeddings