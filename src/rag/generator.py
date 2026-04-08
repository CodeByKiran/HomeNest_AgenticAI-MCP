import sys
sys.path.append("../")
from src.llm.llm_call  import ask_mistral


def generate_answer(query, retrieved_docs):

    context = "\n\n".join(retrieved_docs)

    prompt = f"""
You are a product review analyst.

Use only the reviews below to answer the question.
if the reviews do not contain information needed tp amswer te questiom, say "The Dataset does pt Contain relevant reviews
Reviews:
{context}

Question:
{query}

Provide a clear analytical answer.
"""

    response = ask_mistral(prompt)

    return response