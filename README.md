# RAG from scratch

A small RAG system in plain Python, plus a test with 100 questions to find out if it actually works.

This is the code from my YouTube video, [Build a RAG System with Evals and Reranking in 7 Minutes](https://www.youtube.com/watch?v=PFtU_XxCrf8). Every step is one short file.

| File | What it does |
|---|---|
| `step1_chunk.py` | Cuts the docs into small pieces |
| `step2_embed.py` | Turns every piece into numbers |
| `step3_search.py` | Finds the pieces closest to your question |
| `step4_answer.py` | Puts a model on top to write the answer |
| `step5_test.py` | Runs 100 questions with an answer key |
| `step6_rerank.py` | Adds a reranker and runs the same test again |

## Set it up

You need Python 3. I ran this on Python 3.14, on a Mac.

```bash
git clone https://github.com/nem-bla/rag-from-scratch.git
cd rag-from-scratch
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run it

Go in order, because step 1 and step 2 make the files the others need.

```bash
python step1_chunk.py
python step2_embed.py
python step3_search.py
```

Step 2 downloads a small free model the first time. After that it runs on your own computer, with no API key.

When step 3 asks for a question, try this one:

```text
What does the temperature parameter do when working with large language models?
```

**Step 4 is the only one that needs an API key.** It uses Claude, and each question costs a small amount. Get a key from the [Claude Console](https://platform.claude.com/), then:

```bash
export ANTHROPIC_API_KEY="your-key-here"
python step4_answer.py
```

You can skip step 4 and still run the test:

```bash
python step5_test.py
python step6_rerank.py
```

## What I got

| | Right section in the top three |
|---|---|
| Search only | 89 out of 100 |
| With reranking | 96 out of 100 |

Reranking fixed eight questions and broke one.

This tests the search, not the final answers. If a question has more than one right section, finding one of them counts.

## Use your own files

1. Replace `data/docs.json`. Each section needs a `chunk_link`, a `chunk_heading` and its `text`.
2. Replace `data/questions.json` with about twenty questions you already know the answers to. Each one needs a `question` and its `correct_chunks`, which are the links to the right sections.
3. Run the steps again, then change one thing at a time and keep it if the score goes up.

`step6_rerank.py` prints "out of 100", so change that if you have a different number of questions.

## Credits

- The docs and the 100 questions come from [Anthropic's cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/capabilities/retrieval_augmented_generation), under the MIT license in `data/LICENSE-anthropic-cookbooks.txt`. The docs are an older copy, so use the [current docs](https://platform.claude.com/docs) for real work.
- Embedding model: [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- Reranker: [ms-marco-MiniLM-L6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)

## License

My code is MIT licensed, so use it however you like. The docs and questions in `data/` are Anthropic's, also MIT.
