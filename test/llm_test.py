import os 
import sys

sys.path.append('../src/')
from llm.llm_call import ask_mistral

response = ask_mistral("Explain what product review analysis means")

print(response)