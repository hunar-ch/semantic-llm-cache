import time
from cache import Cache
from llm import call_llm

class SemanticCacheSystem:
    def __init__(self, threshold=0.85):
        self.cache = Cache(threshold=threshold)
        self.log = []

    def answer(self, query):
        start = time.time()
        cached_response, score = self.cache.get(query)

        if cached_response is not None:
            elapsed = time.time() - start
            self._log(query, "HIT", score, elapsed)
            return cached_response

        response = call_llm(query)
        self.cache.set(query, response)
        elapsed = time.time() - start
        self._log(query, "MISS", score, elapsed)
        return response

    def _log(self, query, result, score, elapsed):
        entry = {
            "query": query,
            "result": result,
            "similarity": round(float(score), 3),
            "time_sec": round(elapsed, 3)
        }
        self.log.append(entry)
        print(f"[{result}] score={entry['similarity']} time={entry['time_sec']}s | {query}")

    def print_summary(self):
        hits = sum(1 for e in self.log if e["result"] == "HIT")
        total = len(self.log)
        print(f"\n--- Summary ---")
        print(f"Total queries: {total}")
        print(f"Cache hits: {hits} ({hits/total*100:.1f}%)")
        print(f"Cache misses: {total - hits}")


if __name__ == "__main__":
    system = SemanticCacheSystem(threshold=0.85)

    # quick manual smoke test
    # system.answer("What's the capital of France?")
    # system.answer("What is France's capital city?")  # should hit
    # system.answer("How do I bake bread?")  # should miss

    system.print_summary()