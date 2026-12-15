# STEP 1: cut the docs into small pieces
import json

docs = json.load(open("data/docs.json"))  # already split on the headings

chunks = []
for section in docs:
    heading = section["chunk_heading"]
    words = section["text"].removeprefix(heading).split()

    # if a section is long, cut it every 100 words
    for start in range(0, len(words), 100):
        piece = " ".join(words[start:start + 100])
        text = heading + ": " + piece
        chunks.append({"link": section["chunk_link"], "text": text})

json.dump(chunks, open("data/chunks.json", "w"))

print(f"{len(docs)} sections -> {len(chunks)} chunks")
