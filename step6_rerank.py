# STEP 6: rerank, then run the same test again
from sentence_transformers import CrossEncoder
from step3_search import closest, search, top_three
from step5_test import run_test

# another free model
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2")


def search_and_rerank(question):
    top_20 = closest(question, 20)
    scores = reranker.predict([(question, chunk["text"]) for chunk in top_20])
    ranked = sorted(zip(scores, top_20), key=lambda pair: -pair[0])
    return top_three([chunk for score, chunk in ranked])


if __name__ == "__main__":
    before, _ = run_test(search)
    after, _ = run_test(search_and_rerank)

    print(f"\nSearch only:     {before} out of 100")
    print(f"With reranking:  {after} out of 100")
