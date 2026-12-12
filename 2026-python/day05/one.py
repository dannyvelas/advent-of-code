from typing import Set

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


def get_nums(display: int, amt_pressed: int, seen: Set[int]):
    seen.add(display)
    if amt_pressed == 3:
        return

    for button in line:
        # press first button
        result = press(display, button)

        # click more buttons
        get_nums(result, amt_pressed + 1, seen)


seen = set()
get_nums(0, 0, seen)
print(sum(seen))
