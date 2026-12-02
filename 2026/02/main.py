import fileinput
from collections import Counter
from itertools import cycle

with fileinput.input() as f:
    instructions = [line.strip() for line in f]


def walked_distance(instruction):
    pattern = cycle([*"oygbvr"])
    walked = 0
    for x in instruction:
        while True:
            walked += 1
            if next(pattern) == x:
                break
    return walked


print("Task 1:")
for instruction in instructions:
    print(walked_distance(instruction))

print("Task 2:")
for instruction in instructions:
    pair_distances = {(x, y): walked_distance(x + y) for x in "roygbv" for y in "roygbv"}
    counter = Counter([*instruction])
    current = "r"
    rearranged = ""
    while True:
        left = [k for k in counter if counter[k] > 0]
        if not left:
            break
        to_pick = max(left, key=lambda candidate: pair_distances[(current, candidate)])
        rearranged += to_pick * counter[to_pick]
        counter[to_pick] = 0
        current = to_pick
    print(walked_distance(rearranged))
