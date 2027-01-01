import re        # to find numbers in the reply
import ollama    # to talk to the local models
from questions import make_set


def ask(model, instructions, question, **extra):
    reply = ollama.chat(
        model=model,
        messages=[  # a fresh list each time, so no memory leaks
            {"role": "system", "content": instructions},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0, "seed": 42, "num_ctx": 8192, **extra},  # less random answers
    )
    return reply["message"]["content"]

def final_number(text):
    found = re.findall(r"ANSWER:\s*\**\s*(\d+)", text)  # look for "ANSWER: 42"
    return int(found[-1]) if found else None            # None = wrong format