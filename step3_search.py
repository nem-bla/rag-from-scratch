# STEP 3: find the chunks closest to the question
import json
import numpy as np
from sentence_transformers import SentenceTransformer

chunks = json.load(open("data/chunks.json"))
vectors = np.load("data/vectors.npy")
model = SentenceTransformer("all-MiniLM-L6-v2")


def closest(question, how_many):
    q = model.encode(question, normalize_embeddings=True)  # the question, as numbers
    scores = vectors @ q                                   # compare it to every chunk
    best = np.argsort(-scores)[:how_many]                  # keep the closest ones
    return [chunks[i] for i in best]


def top_three(results):
    # keep three chunks, each from a different section
    picked = {}
    for chunk in results:
        picked.setdefault(chunk["link"], chunk)
    return list(picked.values())[:3]


def search(question):
    return top_three(closest(question, 50))


if __name__ == "__main__":
    question = input("Ask a question: ")
    print("\nQUESTION:", question)
    for n, chunk in enumerate(search(question), 1):
        print(f"\n{n}. {chunk['link'].split('/en/')[-1]}")
        print("  ", chunk["text"][:180] + "...")
