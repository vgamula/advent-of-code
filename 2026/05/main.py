import fileinput
import sys
from collections.abc import Callable
from functools import cache

with fileinput.input() as f:
    buttons_spec = f.readline()

Button = Callable[[int], int]


def parse_button(spec: str) -> Button:
    if spec.isdigit():
        x = int(spec)
        return lambda state: state * 10 + x
    elif spec[0] == "*":
        x = int(spec[1:])
        return lambda state: state * x
    elif spec[0] == "/":
        x = int(spec[1:])
        return lambda state: state // x
    elif "->" in spec:
        _from, _to = map(int, spec.split("->"))
        return lambda state: int(str(state).replace(str(_from), str(_to)))
    elif spec == "oct":
        return lambda state: int(oct(state)[2:])
    elif spec == "bksp":
        return lambda state: state // 10
    assert False, spec


def parse_buttons(buttons_spec: str) -> list[Button]:
    buttons = []
    for spec in buttons_spec.split():
        spec = spec[1:-1]
        buttons.append(parse_button(spec))
    return buttons


buttons = parse_buttons(buttons_spec)


# Part 1
@cache
def all_nums_within_press(current_num: int, presses_left: int) -> set[int]:
    if presses_left == 0:
        return {current_num}
    reachable = {current_num}
    for button in buttons:
        next_num = button(current_num)
        reachable = reachable.union(all_nums_within_press(next_num, presses_left - 1))
    return reachable


print(sum(all_nums_within_press(0, presses_left=3)))


# Part 2
def all_reachable_numbers(start: int):
    seen = set()

    def _go(current_num: int) -> set[int]:
        if current_num in seen or current_num > 9999:
            return

        seen.add(current_num)
        for button in buttons:
            next_num = button(current_num)
            _go(next_num)

    _go(start)
    return seen


sys.setrecursionlimit(10001)
print(sum(all_reachable_numbers(0)))
