# Agent Family

Can instructions evolved by small local LLMs make another LLM better at a puzzle?

**Short answer from this experiment: no clear gain.**

## The puzzle

Three boxes hold coins. The solver follows 10 moves and reports how many coins one box has at the end. Code generates each puzzle from a random seed and knows the correct answer.

## How it works

1. `llama3.2` and `qwen2.5:3b` each write new solver instructions from the current best.
2. `llama3.2` solves practice puzzles using those instructions.
3. A child replaces the best only if it scores higher.
4. After 5 generations, the winner is compared with the original on separate test puzzles.

This is a simple form of evolutionary prompt search. The two parents do not talk to each other in the final version.

## Results

| Measure (out of 50) | Score |
|---|---|
| Best evolved instructions, practice puzzles | 27 |
| Original instructions, test puzzles | 24 |
| Evolved instructions, test puzzles | 25 |

A one-puzzle difference is not evidence of improvement. The practice score can only stay level or rise, because only better children are kept.

## Follow-up tests (practice puzzles)

| Test | Score | Original |
|---|---|---|
| "Instinct": a habit taken from each parent's successful solution | 21/50 | 21/50 |
| My own rule: write all box counts after every move | 19/50 | 21/50 |
| One model call per move | 1/20 | 7/20 |

In the one-move test, my reply parser could not read some formats. The model also made arithmetic errors: in a single-move check it added 14 to one box but subtracted 15 from the other.

## What I learned

- Keep practice and test puzzles separate. A practice score can look better than the real result.
- Read what agents write. One child's "instructions" were only a complaint that its message was cut off.
- Small models gave wrong advice when asked to review their own mistakes.
- Find out where a model fails before adding new features.

## Limits

One solver model, one puzzle type and one full evolution run. Some settings (context size, reply length cap) changed during the project, so compare scores only within the same test.

## Run it

Install [Ollama](https://ollama.com), then:

```bash
ollama pull llama3.2
ollama pull qwen2.5:3b
pip install ollama matplotlib
python run.py    # 5 generations, takes over 2 hours on my laptop
```

## Files

| File | Purpose |
|---|---|
| `questions.py` | Generates puzzles |
| `agent.py` | Calls a model and reads its answer |
| `score.py` | Scores instructions |
| `evolve.py` | Writes child instructions |
| `run.py` | Runs the generations |
| `instinct.py` | Instinct follow-up test |
| `one_move.py` | One-call-per-move follow-up test |