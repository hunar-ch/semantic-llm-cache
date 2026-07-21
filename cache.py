from sentence_transformers import SentenceTransformer
import numpy as np

class Cache:
    def __init__(self, threshold=0.85):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.entries = []  # list of {query_text, embedding, response}
        self.threshold = threshold

    def embed(self, text):
        return self.model.encode(text)

    def get(self, query):
        if not self.entries:
            return None, 0.0

        query_emb = self.embed(query)
        best_score = -1
        best_response = None

        for entry in self.entries:
            score = self._cosine_similarity(query_emb, entry["embedding"])
            if score > best_score:
                best_score = score
                best_response = entry["response"]

        if best_score >= self.threshold:
            return best_response, best_score
        return None, best_score

    def set(self, query, response):
        self.entries.append({
            "query_text": query,
            "embedding": self.embed(query),
            "response": response
        })

    def _cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))