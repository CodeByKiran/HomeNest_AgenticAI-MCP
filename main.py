import os 
import sys
sys.path.append("../")
from src.pipeline.build_vector_db import build_vector_database


print("Starting Pipeline....")
build_vector_database()

print("Pipeline Completed")