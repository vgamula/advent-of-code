import fileinput
import math

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    start = int(f.readline().split()[-1])
    password_length = int(f.readline().split()[-1])


def length(n):
    return len(seed) + (n * (n + 1)) // 2


def char_at(target_idx):
    current_idx = target_idx

    while current_idx >= len(seed):
        step = (math.isqrt(1 + 8 * (current_idx - len(seed))) - 1) // 2 + 1
        current_idx = 2 * step - 2 - current_idx + length(step - 1)

    return seed[current_idx]


solve = lambda position: "".join(map(char_at, range(position - 1, position - 1 + password_length)))

print(solve(start))
print(solve(start + 100000000000000))
