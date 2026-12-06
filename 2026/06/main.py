import fileinput
import heapq
import math
import re
from collections import defaultdict
from copy import deepcopy
from itertools import combinations

with fileinput.input() as f:
    lines = [l.strip() for l in f]

graph = defaultdict(set)
for l in lines:
    start, *connections = map(int, re.findall(r"\d+", l))
    for c in connections:
        graph[start].add(c)
        graph[c].add(start)


def find_shortest_distance(start, stop):
    pq = [(0, start, [start])]
    distance_to = defaultdict(lambda: float("inf"))
    distance_to[start] = 0
    while pq:
        distance, current, path = heapq.heappop(pq)
        if current == stop:
            return path
        for n in graph[current]:
            next_distance = distance + 1
            if next_distance < distance_to[n]:
                distance_to[n] = next_distance
                heapq.heappush(pq, (next_distance, n, path + [n]))
    assert False


n = int(math.sqrt(len(graph)))


def untangle():
    eligible_for_corners = [k for k in graph if len(graph[k]) == 2]
    grid = [[-1] * n for _ in range(n)]
    grid[0][0] = initial_corner = eligible_for_corners.pop()

    placed = set()
    for a, b in combinations(eligible_for_corners, 2):
        s_to_a = find_shortest_distance(initial_corner, a)
        s_to_b = find_shortest_distance(initial_corner, b)
        if len(s_to_a) == len(s_to_b):
            placed = {initial_corner}
            for i in range(n):
                grid[i][0] = s_to_a[i]
                grid[0][i] = s_to_b[i]
                placed.add(grid[i][0])
                placed.add(grid[0][i])
            break

    for i in range(1, n):
        for j in range(1, n):
            top_neighbor, left_neighbor = grid[i - 1][j], grid[i][j - 1]
            grid[i][j] = next(iter((graph[top_neighbor] & graph[left_neighbor]) - placed))
            placed.add(grid[i][j])

    return grid


grid = untangle()
print(grid[n // 2][n // 2])


def find_coord_of(grid, x):
    for i in range(n):
        for j in range(n):
            if grid[i][j] == x:
                return (i, j)
    assert False


to_vec = lambda a, b: (a[0] - b[0], a[1] - b[1])

target_one = (47, 30)
target_two = (29, 59)
target_three = (56, 35)


def find_target_vectors(one, two, three):
    return {(1, 2): to_vec(one, two), (2, 3): to_vec(two, three), (1, 3): to_vec(one, three)}


def task2(grid):
    grid = deepcopy(grid)
    target_vecs = find_target_vectors(target_one, target_two, target_three)
    for i in range(4):
        grid = [list(reversed(x)) for x in zip(*grid)]
        grid2 = [list(reversed(x)) for x in grid]
        for g in [grid, grid2]:
            vecs = find_target_vectors(c_one := find_coord_of(g, 1), find_coord_of(g, 2), find_coord_of(g, 3))
            if vecs == target_vecs:
                shift_vec = to_vec(target_one, c_one)
                p2026 = find_coord_of(g, 2026)
                return p2026[0] + shift_vec[0], p2026[1] + shift_vec[1]
    assert False


if n == 41:
    print("{},{}".format(*task2(grid)))
