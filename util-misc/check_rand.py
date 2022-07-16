import random

N = 10_000

stats = {}

for _k in range(N**2):
    print(_k, end="\r")
    n = random.randint(0, N-1)
    if n in stats:
        stats[n] += 1
    else:
        stats[n] = 1

for n in range(N):
    print(n, stats[n])

