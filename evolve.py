from questions import make_set   # not used directly, score() builds the sets
from score import RULES, score
from agent import ask

def write_child(writer, parent, seed):
    example = make_set(seed=200, n=1)[0][0]  # not a practice or test puzzle
    request = (
        f"Here is an example puzzle:\n{example}\n\n"
        "Do NOT solve it. Another AI will solve similar puzzles with new numbers. "
        "Write at most 4 short instructions on HOW to work through them without "
        "mistakes. No numbers, no answer."
    )

    current = parent.replace(RULES, "").strip()  # parent's instructions only
    if current:  # later generations build on the winner
        request += f"\n\nImprove on these current instructions:\n{current}"

    text = ask(writer, "You write instructions for a puzzle solver. Output only them.",
               request, temperature=0.8, seed=seed, num_predict=150)
    lines = [l for l in text.splitlines() if "ANSWER" not in l]  # drop fake answers
    return "\n".join(lines) + "\n" + RULES  # keep the real answer format
