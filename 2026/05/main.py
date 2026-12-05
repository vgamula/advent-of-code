import fileinput
from collections.abc import Callable

with fileinput.input() as f:
    buttons_spec = f.readline()

Button = Callable[[int], int]


def parse_button(spec: str) -> Button:
    spec = spec.strip("[").strip("]")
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


buttons = [parse_button(spec) for spec in buttons_spec.split()]


def all_nums_within_press(current_num: int, presses_left: int) -> set[int]:
    seen = {current_num}
    next_numbers_to_process = {current_num}

    for _ in range(presses_left):
        tmp = set()
        for button in buttons:
            tmp.update(button(number) for number in next_numbers_to_process)

        next_numbers_to_process = tmp - seen
        seen.update(next_numbers_to_process)

    return seen


print(sum(all_nums_within_press(0, presses_left=3)))


# Part 2
def all_reachable_numbers(start: int) -> set[int]:
    seen = {start}
    stack = [start]

    while stack:
        current = stack.pop()

        for button in buttons:
            next_num = button(current)
            if next_num <= 9999 and next_num not in seen:
                seen.add(next_num)
                stack.append(next_num)

    return seen


print(sum(all_reachable_numbers(0)))
