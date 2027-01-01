from questions import make_set
from agent import ask, final_number
import time

RULES = "Solve step by step. End with 'ANSWER: <number>'."

def score(model, instructions, seed, n=20):
    right = 0
    for i, (q, correct) in enumerate(make_set(seed, n), start=1):
        got = final_number(ask(model, instructions, q))
        right += got == correct  # True counts as 1
        print(f"  {model} question {i}/{n}: said {got}, correct {correct}", flush=True)
    return right

if __name__ == "__main__":  # run the test only for "python score.py"
    for model in ["llama3.2", "qwen2.5:3b"]:
        start = time.time()
        right = score(model, RULES, seed=1, n=20)
        print(f"{model}: {right}/20 in {time.time() - start:.0f} seconds")