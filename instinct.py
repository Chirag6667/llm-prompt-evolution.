from questions import make_set
from agent import ask, final_number
from score import RULES, score

def instinct(model):
    for q, correct in make_set(seed=300, n=20):  # separate from practice and test
        text = ask(model, RULES, q)
        if final_number(text) == correct:        # learn only from a success
            request = (f"This working got the right answer:\n{text}\n\n"
                       "In one sentence under 20 words, give the habit that kept "
                       "track of the boxes. No numbers.")
            reply = ask(model, "You describe habits.", request, num_predict=60)
            return reply.strip().split("\n")[0]  # first line only
    return ""                                    # no success, nothing to pass on


block = "Instincts:\n"
for model in ["llama3.2", "qwen2.5:3b"]:  # both parents contribute
    habit = instinct(model)
    print(model, "instinct:", habit)       # read it before trusting it
    block += f"- {habit}\n"


family = {
    "original": RULES,
    "instinct": block + RULES,
    # my rule, not the agents': a comparison
    "my_rule": "After every move, write the counts as A=.. B=.. C=..\n" + RULES,
}
results = {name: score("llama3.2", text, seed=100, n=50) for name, text in family.items()}
print(results)