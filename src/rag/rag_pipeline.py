import sys
sys.path.append("../")
from src.rag.retriever import ReviewRetriever
from src.rag.generator import generate_answer


class ReviewRAG:

    def __init__(self):
        self.retriever = ReviewRetriever()

    def ask(self, query):

        docs = self.retriever.retrieve(query)

        answer = generate_answer(query, docs)

        return answer