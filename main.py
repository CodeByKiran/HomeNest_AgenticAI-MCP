import os 
import sys
sys.path.append("../")

""" 
from src.pipeline.build_vector_db import build_vector_database


print("Starting Pipeline....")
build_vector_database()

print("Pipeline Completed") """

from src.rag.rag_pipeline import ReviewRAG

rag = ReviewRAG()

query = "What issues do customers report about HomeNest cameras?"

response = rag.ask(query)

print("\nAnswer:\n")
print(response)

"""  
User Question
      │
      ▼
Embed Query
      │
      ▼
Vector Search
      │
      ▼
Retrieve Relevant Reviews
      │
      ▼
Build Prompt
      │
      ▼
Mistral LLM
      │
      ▼
Generated Insight
"""