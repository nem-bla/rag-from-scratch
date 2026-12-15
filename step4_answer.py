# STEP 4: put a model on top
import anthropic
from step3_search import search, chunks

RULES = """Only answer using these sections.
If the answer isn't in there, say you don't know.
Answer in two short sentences, plain text.
Then, on a new line, name the one section you used."""

question = input("Ask a question: ")

sections = ""
for chunk in search(question):
    sections += f"Section: {chunk['link']}\n"

    # add the piece before and after, so nothing is cut off
    i = chunks.index(chunk)
    for piece in chunks[max(i - 1, 0):i + 2]:
        if piece["link"] == chunk["link"]:
            sections += piece["text"] + "\n\n"

client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    system=RULES,
    messages=[{"role": "user", "content": sections + "Question: " + question}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
