# STEP 5: does it actually work? 100 questions, with an answer key
import json
from step3_search import search

questions = json.load(open("data/questions.json"))


def run_test(search):
    points, misses = 0, []

    for q in questions:
        found = [chunk["link"] for chunk in search(q["question"])]

        # a point if a right section is in the top three
        if any(link in q["correct_chunks"] for link in found):
            points += 1
        else:
            misses.append((q, found))

    return points, misses


if __name__ == "__main__":
    points, misses = run_test(search)

    for q, found in misses:
        print("\nMISSED:", q["question"])
        print("  found:     ", "\n              ".join(l.split("/en/")[-1] for l in found))
        print("  should be: ", "\n              ".join(l.split("/en/")[-1] for l in q["correct_chunks"]))

    print(f"\nSCORE: {points} out of {len(questions)}")
