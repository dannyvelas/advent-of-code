from typing import Set
import math

line = [x.strip("[]") for x in open("input.txt").read().strip().split(" ")]


def num_len(x: int) -> int:
    return len(str(x))
    # if x == 0:
    #    return 1
    # return math.floor(math.log10(x)) + 1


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


def get_nums(display: int, seen: Set[int]):
    if display in seen:
        return
    seen.add(display)

    for button in line:
        # press first button
        result = press(display, button)

        # click more buttons
        get_nums(result, seen)


seen = set()
get_nums(0, seen)
print(seen)
