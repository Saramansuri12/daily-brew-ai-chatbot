
import glob
import time
import json

from llm import call_llm


def load_kb():
    text = ""

    for path in sorted(glob.glob("kb/*.txt*")):
        with open(path, encoding="utf-8") as file:
            text += file.read() + "\n"

    return text


SYSTEM_PROMPT = """You are Brew Buddy,
the friendly assistant for Daily Brew coffee.

Answer ONLY using the knowledge base below.

If the answer is not available,
say you are not sure and offer support.

Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""


def answer(question):
    kb = load_kb()

    start = time.time()

    text, tok_in, tok_out = call_llm(
        SYSTEM_PROMPT.format(kb=kb),
        question
    )

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2)
    }


if __name__ == "__main__":

    with open("eval/questions.txt", encoding="utf-8") as file:
        questions = [
            q.strip()
            for q in file
            if q.strip()
        ]

    results = [answer(q) for q in questions]

    with open("results_baseline.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print("Baseline completed:", len(results), "questions")
