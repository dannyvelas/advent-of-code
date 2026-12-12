from typing import Set
import math
from collections import deque

line = [x.strip("[]") for x in open("input.txt").read().strip().split(" ")]


def num_len(x: int) -> int:
    if x == 0:
        return 1
    return math.floor(math.log10(x)) + 1


def press(display: int, button: str) -> int:
    if button == "oct":
        oct_num = int(oct(display)[2:])
        return oct_num if num_len(oct_num) <= 4 else display
    elif button == "bksp":
        return display // 10
    elif button[0] == "*":
        product = int(display) * int(button[1:])
        return product if num_len(product) <= 4 else display
    elif button[0] == "/":
        return int(display) // int(button[1:])
    elif "->" in button:
        indx = button.index("-")
        source = button[:indx]
        dest = button[indx + 2 :]
        return int(str(display).replace(source, dest))
    else:
        return display if num_len(display) == 4 else int(display) * 10 + int(button)


def get_nums():
    seen = set()

    q = deque()
    q.append(0)

    while q:
        display = q.popleft()
        for button in line:
            result = press(display, button)
            if result not in seen:
                q.append(result)
            seen.add(result)
    return sum(seen)


print(get_nums())
