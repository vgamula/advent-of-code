import fileinput
from collections import Counter
from functools import cache
from itertools import cycle

with fileinput.input() as f:
    instructions = [line.strip() for line in f]


@cache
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
    counter = Counter([*instruction])
    current = "r"
    rearranged = ""
    while counter:
        to_pick = max(counter, key=lambda candidate: walked_distance(current + candidate))
        rearranged += to_pick * counter[to_pick]
        del counter[to_pick]
        current = to_pick
    print(walked_distance(rearranged))
