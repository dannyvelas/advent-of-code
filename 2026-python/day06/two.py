from collections import defaultdict, deque
from typing import DefaultDict, Set, Dict

m = defaultdict(set)
with open("input.txt") as f:
    for line in f:
        stripped = line.strip()
        parent, cnxns = stripped.split("-")
        for cnx in cnxns.split(","):
            m[parent].add(cnx)
            m[cnx].add(parent)


def bfs(m: DefaultDict[int, Set], start: int) -> Dict[int, int]:
    q = deque([(0, start)])
    coords = {start: 0}
    while q:
        pdist, top = q.popleft()
        for neighbor in m[top]:
            if neighbor in coords:
                continue
            q.append((pdist + 1, neighbor))
            coords[neighbor] = pdist + 1
    return coords


# set random corner and treat it as (0,0)
corners = [x for x in m if len(m[x]) == 2]
distA = bfs(m, corners[0])
corner2 = min([c for c in corners if c != corners[0]], key=lambda x: distA[x])
distB = bfs(m, corner2)
