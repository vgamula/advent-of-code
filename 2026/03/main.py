import fileinput
from itertools import combinations

with fileinput.input() as f:
    grid = [list(s.strip()) for s in f if s.strip()]

n = len(grid)

filled_positions = {(i, j) for i in range(n) for j in range(n) if grid[i][j] == "#"}


def task1():
    result = set()
    for p1 in filled_positions:
        i, j = p1
        for k in range(1, n):
            p2 = i, j + k
            p3 = i + k, j
            p4 = i + k, j + k
            if p2 in filled_positions and p3 in filled_positions and p4 in filled_positions:
                result.add(tuple(sorted([p1, p2, p3, p4])))
    return len(result)


def task2():
    result = set()
    for p1, p2 in combinations(filled_positions, 2):
        i1, j1 = p1
        i2, j2 = p2

        mi, mj = (i1 + i2) / 2, (j1 + j2) / 2

        vi, vj = i2 - i1, j2 - j1
        rvi, rvj = -vj / 2, vi / 2

        p3 = mi + rvi, mj + rvj
        p4 = mi - rvi, mj - rvj

        if p3 in filled_positions and p4 in filled_positions:
            result.add(tuple(sorted([p1, p2, p3, p4])))
    return len(result)


print(task1())
print(task2())
