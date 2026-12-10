"""
- position
- current char
- destination char

- compute dest_char - current_char (0-5)
- is difference > 0 (e.g. current_char is BEFORE current_char)
    jump(difference)
- otherwise:
    jump(6 + difference)


suppose:
- dest_char = r    (0)
- current_char = o (1)

difference =  0-1 = -1

6 + -1 =  5
"""

pos = 0
pos_m = {y: x for x, y in zip([i for i in range(6)], "roygbv")}

with open("input.txt") as f:
    for line in f.readline().strip():
        for b in line:
            curr_char_pos = pos % 6

            dest_char = b
            dest_char_pos = pos_m[dest_char]
            diff = dest_char_pos - curr_char_pos
            if diff > 0:
                pos += diff
            else:
                pos += diff + 6
print(pos)
