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


def bfs(m: DefaultDict[int, Set], start: int, target: int) -> int:
    i = 0
    q = deque([start])
    seen = set([start])

    while q:
        top = q.popleft()
        if i == target:
            return top
        for neighbor in m[top]:
            if neighbor in seen:
                continue
            q.append(neighbor)
            seen.add(neighbor)
        i += 1
    return -1


corner = next(x for x in m if len(m[x]) == 2)
target = len(m) // 2
print(bfs(m, corner, target))
