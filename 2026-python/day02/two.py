from collections import Counter

"""
rybryb


- curr_char = r
- fn(r) -> rvbgyo
- *ybryb (r)
- 6
- curr_char = r
- fn(r) -> rvbgyo
- *yb*yb (r)
- 6
- curr_char = r. 0
- fn(r) -> rvbgyo. 054321
- *y**yb (b)
- 4
- curr_char = b  . 4
- fn(r) -> bgyorv. 432105
- *y**y* (b)
- 6
- curr_char = b
- fn(r) -> bgyorv
- ****y* (y)
- 4
- curr_char = y. 2
- fn(r) -> yorvbg. 210543.
- ****** (y)
- 6

v = 543210

- make input a frequency map. * above is the same as map[x] -= 1


3  -> 5
4  -> 4
5  -> 3
"""


def get_best_jump(c: int, freq: Counter) -> int | None:
    for i in range(6):
        curr_best = (c - i) % 6
        if freq[curr_best] != 0:
            freq[curr_best] -= 1
            return 6 - i
    return None


# load input
order = "roygbv"
freq = Counter()
with open("input.txt") as f:
    for b in f.read().strip():
        freq[order.index(b)] += 1

pos = 0
while True:
    best_jump = get_best_jump(pos % 6, freq)
    if best_jump is None:
        break
    pos += best_jump

print(pos)
