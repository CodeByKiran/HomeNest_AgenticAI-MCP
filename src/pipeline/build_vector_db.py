import os
import pandas as pd

import sys
sys.path.append("../")
from src.ingestion.load_reviews import load_reviews
from src.preprocessing.build_documents import build_documents
from src.embeddings.embedder import ReviewEmbedder
from src.vectorstore.faiss_store import FaissVectorStore


VECTOR_PATH = "data/vector_store"


def build_vector_database():
    
    print("Vector DB Creation Started")
    df = load_reviews()

    docs = build_documents(df)

    embedder = ReviewEmbedder()

    embeddings = embedder.embed_documents(docs)

    dim = len(embeddings[0])

    store = FaissVectorStore(dim)

    store.add_documents(embeddings, docs)

    os.makedirs(VECTOR_PATH, exist_ok=True)

    store.save(VECTOR_PATH)

    print("Vector DB created successfully")