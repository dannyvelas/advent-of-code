from collections import defaultdict, deque
from typing import DefaultDict, Set

m = defaultdict(set)
with open("input.txt") as f:
    for line in f:
        stripped = line.strip()
        parent, cnxns = stripped.split("-")
        for cnx in cnxns.split(","):
            m[parent].add(cnx)
            m[cnx].add(parent)


def bfs(m: DefaultDict[int, Set], start: int, target: int, perimeter: Set[int]) -> int:
    i = 0
    q = deque([start])
    seen = set([start])

    while q:
        top = q.popleft()
        if i == target:
            return top
        sorted_neighbors = sorted(m[top], key=lambda x: x not in perimeter)
        for neighbor in sorted_neighbors:
            if neighbor in seen:
                continue
            q.append(neighbor)
            seen.add(neighbor)
        i += 1
    return -1


perimeter = set([x for x in m if len(m[x]) < 4])
corner = next(x for x in m if len(m[x]) == 2)
target = len(m) // 2
print(bfs(m, corner, target, perimeter))
