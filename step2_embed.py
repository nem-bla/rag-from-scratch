# STEP 2: turn every chunk into numbers
import json
import numpy as np
from sentence_transformers import SentenceTransformer

chunks = json.load(open("data/chunks.json"))
texts = [chunk["text"] for chunk in chunks]

# a free model that runs on my laptop
model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode(texts, normalize_embeddings=True)

np.save("data/vectors.npy", vectors)

print(f"{vectors.shape[0]} chunks, {vectors.shape[1]} numbers each")
print("Here's the start of the first one:", vectors[0][:5].round(2))
