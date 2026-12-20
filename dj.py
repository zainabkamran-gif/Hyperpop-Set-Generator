import pandas as pd

songs = pd.read_csv("songs.csv")

def key_distance(k1, k2):
    n1, n2 = int(k1[:-1]), int(k2[:-1])
    gap = abs(n1 - n2)
    gap = min(gap, 12 - gap)  # the wheel loops around
    if k1[-1] != k2[-1]:
        gap += 1
    return gap

def cost(a, b):
    return (abs(a.bpm - b.bpm)
            + 1.5 * key_distance(a.key, b.key)
            + 0.7 * abs(a.energy - b.energy))

# greedy: always pick the cheapest next song
remaining = list(songs.index)
current = remaining.pop(0)
order = [current]

while remaining:
    best = min(remaining, key=lambda i: cost(songs.loc[current], songs.loc[i]))
    remaining.remove(best)
    order.append(best)
    current = best

total = 0
for i in range(len(order) - 1):
    a = songs.loc[order[i]]
    b = songs.loc[order[i + 1]]
    c = cost(a, b)
    total += c
    print(f"{a.title} -> {b.title}: cost {c:.1f}")

print(f"Total cost: {total:.1f}")
import random

def total_cost(order):
    return sum(cost(songs.loc[order[i]], songs.loc[order[i + 1]])
               for i in range(len(order) - 1))

greedy_cost = total_cost(order)

random_costs = []
for _ in range(1000):
    shuffled = list(songs.index)
    random.shuffle(shuffled)
    random_costs.append(total_cost(shuffled))

print(f"Greedy total cost: {greedy_cost:.1f}")
print(f"Average random cost: {sum(random_costs) / len(random_costs):.1f}")
print(f"Best random cost: {min(random_costs):.1f}")

def greedy(start):
    remaining = list(songs.index)
    remaining.remove(start)
    path = [start]
    current = start
    while remaining:
        best = min(remaining, key=lambda i: cost(songs.loc[current], songs.loc[i]))
        remaining.remove(best)
        path.append(best)
        current = best
    return path

best_greedy = min((greedy(s) for s in songs.index), key=total_cost)
print("Greedy from best start:", songs.loc[best_greedy, "title"].tolist())
print(f"Greedy from best start cost: {total_cost(best_greedy):.1f}")
import matplotlib.pyplot as plt

ordered = songs.loc[best_greedy]
labels = [t[:14] for t in ordered.title]
x = range(len(ordered))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

ax1.plot(x, ordered.bpm, marker="o")
ax1.set_ylabel("BPM")
ax1.set_title("Your DJ set, in order")

ax2.plot(x, ordered.energy, marker="o", label="Energy (1-10)")
ax2.plot(x, [int(k[:-1]) for k in ordered.key], marker="s", label="Camelot number")
ax2.set_ylabel("Energy / key number")
ax2.legend()

ax2.set_xticks(list(x))
ax2.set_xticklabels(labels, rotation=45, ha="right")

plt.tight_layout()
plt.savefig("set.png")
print("Saved chart to set.png")