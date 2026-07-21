from cache import Cache
from llm import call_llm
from test_queries import TEST_GROUPS

def flatten_with_expected(groups):
    """
    Returns list of (query, topic, expected_hit_topic).
    Normal groups: first query is the 'seed' (expected miss), rest are
    paraphrases expected to hit the seed's topic.
    Standalone groups: every query is independent — always expected to miss,
    and each gets its own unique topic so accidental hits between them
    still register as false positives.
    """
    flat = []
    for g in groups:
        if g.get("standalone"):
            for i, q in enumerate(g["queries"]):
                unique_topic = f'{g["topic"]}_{i}'  # each query is its own "topic"
                flat.append((q, unique_topic, None))  # never expected to hit
        else:
            for i, q in enumerate(g["queries"]):
                expected_hit = g["topic"] if i > 0 else None
                flat.append((q, g["topic"], expected_hit))
    return flat

def run_trial(threshold, verbose=True):
    cache = Cache(threshold=threshold)
    topic_of_cached_response = {}
    results = []

    if verbose:
        print(f"\n{'='*60}")
        print(f"THRESHOLD = {threshold}")
        print(f"{'='*60}")

    for query, topic, expected_hit in flatten_with_expected(TEST_GROUPS):
        cached_response, score = cache.get(query)

        if cached_response is not None:
            got_topic = topic_of_cached_response.get(cached_response, "UNKNOWN")
            is_false_positive = (got_topic != topic) 
            results.append({
                "query": query, "topic": topic, "action": "HIT",
                "score": round(float(score), 3),
                "false_positive": is_false_positive,
                "missed_paraphrase": False
            })
            if verbose:
                tag = "FALSE POSITIVE" if is_false_positive else "correct hit"
                print(f"  [HIT ] score={results[-1]['score']:.3f} ({tag:15s}) :: {query}")
        else:
            response = call_llm(query)  #calling the llm, only on miss
            cache.set(query, response)
            topic_of_cached_response[response] = topic
            is_missed_paraphrase = (expected_hit is not None)
            results.append({
                "query": query, "topic": topic, "action": "MISS",
                "score": round(float(score), 3),
                "false_positive": False,
                "missed_paraphrase": is_missed_paraphrase
            })
            if verbose:
                tag = "MISSED PARAPHRASE" if is_missed_paraphrase else "correct miss"
                print(f"  [MISS] score={results[-1]['score']:.3f} ({tag:17s}) :: {query}")

    return results

def summarize(results, threshold, num_topics):
    total = len(results)
    hits = sum(1 for r in results if r["action"] == "HIT")
    misses = total - hits

    false_positives = [r for r in results if r["false_positive"]]
    missed_paraphrases = [r for r in results if r["missed_paraphrase"]]
    expected_hit_queries = total - num_topics

    fp_rate = len(false_positives) / hits * 100 if hits > 0 else 0.0
    miss_rate = (
        len(missed_paraphrases) / expected_hit_queries * 100
        if expected_hit_queries > 0 else 0.0
    )

    print(f"\n--- Summary: threshold {threshold} ---")
    print(f"Total queries:          {total}")
    print(f"Cache hits:             {hits}")
    print(f"Cache misses:           {misses}")
    print(f"False positive rate:    {len(false_positives)}/{hits} hits were wrong-topic ({fp_rate:.1f}%)")
    print(f"Missed paraphrase rate: {len(missed_paraphrases)}/{expected_hit_queries} paraphrases should've hit ({miss_rate:.1f}%)")

    if false_positives:
        print(f"\nFalse positives:")
        for r in false_positives:
            print(f"  score={r['score']} topic={r['topic']} :: {r['query']}")

    if missed_paraphrases:
        print(f"\nMissed paraphrases:")
        for r in missed_paraphrases:
            print(f"  score={r['score']} topic={r['topic']} :: {r['query']}")

    return {
        "threshold": threshold,
        "hit_rate": round(hits/expected_hit_queries*100, 1),
        "false_positive_rate": round(fp_rate, 1),
        "missed_paraphrase_rate": round(miss_rate, 1),
    }

if __name__ == "__main__":
    num_topics = len(TEST_GROUPS)  # one seed miss expected per topic
    all_summaries = []
    for threshold in [0.75, 0.85, 0.90]:
        results = run_trial(threshold, verbose=True)
        summary = summarize(results, threshold, num_topics)
        all_summaries.append(summary)

    print(f"\n{'='*60}")
    print("FINAL COMPARISON ACROSS THRESHOLDS")
    print(f"{'='*60}")
    print(f"{'Threshold':<12}{'Hit Rate':<12}{'False Pos Rate':<18}{'Missed Rate':<12}")
    for s in all_summaries:
        print(f"{s['threshold']:<12}{s['hit_rate']}%{'':<7}{s['false_positive_rate']}%{'':<13}{s['missed_paraphrase_rate']}%")