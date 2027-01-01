import random  # for changing the numbers

def shopping(rng):
    price = rng.randint(12, 95)      # cost of one item
    qty = rng.randint(3, 15)         # how many are bought
    paid = price * qty + rng.randint(5, 200)  # money given, always enough
    q = (f"One item costs ₹{price}. You buy {qty} and pay ₹{paid}. "
         "How much change do you get?")
    return q, paid - price * qty     # question and correct answer

def tracking(rng, steps=10):
    names = ["A", "B", "C"]
    box = {n: rng.randint(10, 50) for n in names}  # starting coins
    lines = [f"Box {n} has {box[n]} coins." for n in names]

    for _ in range(steps):
        src, dst = rng.sample(names, 2)  # two different boxes
        if rng.random() < 0.5:           # half the time: move half
            k = box[src] // 2
            lines.append(f"Move half of box {src} (round down) to box {dst}.")
        else:                            # otherwise: move a few coins
            k = min(rng.randint(3, 15), box[src])  # never more than it has
            lines.append(f"Move {k} coins from box {src} to box {dst}.")
        box[src] -= k                    # update the real counts
        box[dst] += k

    target = rng.choice(names)           # which box we ask about
    lines.append(f"How many coins are in box {target} now?")
    return " ".join(lines), box[target]

def make_set(seed, n=20):
    rng = random.Random(seed)        # same seed, same questions
    return [tracking(rng) for _ in range(n)]
