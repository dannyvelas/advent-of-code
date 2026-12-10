grid = []
n, m = 0, 0
with open("input.txt") as file:
    for line in file:
        stripped = line.strip()
        n += 1
        m = len(stripped) if m == 0 else m
        grid.append(stripped)


def count_amt_sqrs(i: int, j: int) -> int:
    if grid[i][j] == ".":
        return 0
    amt_sqrs = 0
    tr = j + 1
    bl = i + 1
    # count regular squares
    while tr < m and bl < n:
        if grid[i][tr] == "#" and grid[bl][j] == "#" and grid[bl][tr] == "#":
            amt_sqrs += 1
        tr, bl = tr + 1, bl + 1

    # count diagonal squares
    for dx in range(1, m):
        for dy in range(1, n):
            # do 3 checks
            tr_hash = i + dy < n and j + dx < m and grid[i + dy][j + dx] == "#"
            br_hash = (
                i + dx + dy < n
                and 0 <= (j + (dx - dy)) < m
                and grid[i + dx + dy][j + (dx - dy)] == "#"
            )
            bl_hash = i + dx < n and j - dy >= 0 and grid[i + dx][j - dy] == "#"
            if tr_hash and br_hash and bl_hash:
                amt_sqrs += 1

    return amt_sqrs


total_sqrs = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        total_sqrs += count_amt_sqrs(i, j)
print(total_sqrs)
