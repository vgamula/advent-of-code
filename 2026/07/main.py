import fileinput
from dataclasses import dataclass

import z3

with fileinput.input() as f:
    specs = [line.split() for line in f]


@dataclass
class Node:
    label: str
    i: z3.ArithRef
    j: z3.ArithRef


nodes = {}


def get_node(label):
    if label not in nodes:
        nodes[label] = Node(label, z3.Real(f"{label}_i"), z3.Real(f"{label}_j"))
    return nodes[label]


solver = z3.Solver()


for spec in specs:
    match spec:
        case [node, _, "at", i_j]:
            i, j = map(int, i_j.split(","))
            node = get_node(node)
            solver.add(node.i == i)
            solver.add(node.j == j)
        case [node, _, i_j, "from", node_a]:
            node = get_node(node)
            node_a = get_node(node_a)
            di, dj = map(int, i_j.split(","))
            solver.add(node.i == node_a.i + di)
            solver.add(node.j == node_a.j + dj)
        case [node, "is", "between", node_a, "and", node_b]:
            node = get_node(node)
            node_a = get_node(node_a)
            node_b = get_node(node_b)
            solver.add(2 * node.i == node_a.i + node_b.i)
            solver.add(2 * node.j == node_a.j + node_b.j)
        case _:
            assert False, spec

if solver.check() == z3.sat:
    model = solver.model()

    def coords_of(target):
        target = nodes[target]
        i, j = model[target.i], model[target.j]
        return i, j

    print(*coords_of("SHOVEL"), sep=",")
    print(*coords_of("X"), sep=",")
else:
    print("No solution found.")
