import re
from questions import make_set
from agent import ask
from score import RULES, score

def do_move(model, counts, move):
    now = " ".join(f"{k}={v}" for k, v in counts.items())  # e.g. A=24 B=39 C=28
    text = ask(model,
               "Apply exactly one move. Work briefly, then end with: A=<number> B=<number> C=<number>",
               f"Current counts: {now}\nMove: {move}", num_predict=200)
    found = re.findall(r"A\s*=\s*(\d+)\D+?B\s*=\s*(\d+)\D+?C\s*=\s*(\d+)", text)
    return dict(zip("ABC", map(int, found[-1]))) if found else None  # None = bad format


def solve(model, puzzle):
    counts = {n: int(v) for n, v in re.findall(r"Box (\w) has (\d+)", puzzle)}  # start
    for move in re.findall(r"Move [^.]+\.", puzzle):  # one move at a time
        counts = do_move(model, counts, move)
        if counts is None:                            # unreadable reply
            return None
    target = re.search(r"in box (\w) now", puzzle).group(1)  # which box is asked
    return counts[target]


right = 0
for i, (q, correct) in enumerate(make_set(seed=100, n=20), start=1):
    got = solve("llama3.2", q)
    right += got == correct
    print(f"{i}/20: said {got}, correct {correct}", flush=True)

print("One move per call:", right, "/ 20")
print("Original:", score("llama3.2", RULES, seed=100, n=20), "/ 20")