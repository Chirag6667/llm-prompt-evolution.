from evolve import write_child
from score import RULES, score

best = RULES
best_score = score("llama3.2", best, seed=100, n=50)  # practice puzzles
history = [best_score]                                # for the chart

for gen in range(1, 6):
    for i, writer in enumerate(["llama3.2", "qwen2.5:3b"]):  # both parents write
        child = write_child(writer, best, seed=gen * 10 + i)
        s = score("llama3.2", child, seed=100, n=50)
        if s > best_score:            # survives only if strictly better
            best, best_score = child, s
    history.append(best_score)
    print("GEN", gen, "best:", best_score, "/ 50", flush=True)

import matplotlib.pyplot as plt

print("BEST INSTRUCTIONS:\n", best)
print("TEST original:", score("llama3.2", RULES, seed=1, n=50))
print("TEST evolved:", score("llama3.2", best, seed=1, n=50))

plt.plot(history, marker="o")
plt.xlabel("Generation")
plt.ylabel("Practice score out of 50")
plt.savefig("evolution.png")  # image for your portfolio