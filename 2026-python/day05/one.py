from typing import Set
from collections import deque

line = [x.strip("[]") for x in open("input.txt").read().strip().split(" ")]


def press(display: int, button: str) -> int:
    if button == "oct":
        return int(oct(display)[2:])
    elif button == "bksp":
        return display // 10
    elif button[0] == "*":
        return int(display) * int(button[1:])
    elif button[0] == "/":
        return int(display) // int(button[1:])
    elif "->" in button:
        indx = button.index("-")
        source = button[:indx]
        dest = button[indx + 2 :]
        return int(str(display).replace(source, dest))
    else:
        return int(display) * 10 + int(button)


def get_nums():
    seen = set()

    q = deque()
    q.append((0, 0))

    while q:
        amt_presses, display = q.popleft()
        if amt_presses == 3:
            break
        for button in line:
            result = press(display, button)
            seen.add(result)
            q.append((amt_presses + 1, result))
    return sum(seen)


print(get_nums())
