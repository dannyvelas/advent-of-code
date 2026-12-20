from collections import defaultdict, deque
from typing import List

m = defaultdict(list)
coords = {}

with open("input.txt") as file:
    for line in file:
        stripped = line.strip()
        splitline = stripped.split(" ")
        if "at" in stripped:
            x, y = splitline[-1].split(",")
            coords[splitline[0]] = (int(x), int(y))
        elif "between" in stripped:
            m[splitline[0]].append(("btw", splitline[-3], splitline[-1]))
            m[splitline[-3]].append(("outer", splitline[0], splitline[-1]))
            m[splitline[-1]].append(("outer", splitline[0], splitline[-3]))
        else:
            x, y = splitline[2].split(",")
            m[splitline[0]].append(("off", -int(x), -int(y), splitline[-1]))
            m[splitline[-1]].append(("off", int(x), int(y), splitline[0]))


def bfs(starts: List[int]):
    q = deque(starts)

    while q:
        top = q.popleft()
        if top == "X":
            return coords["X"]
        for neighbor in m[top]:
            match neighbor[0]:
                case "btw":
                    if neighbor[1] in coords and neighbor[2] in coords:
                        continue
                    elif neighbor[1] not in coords and neighbor[2] not in coords:
                        continue
                    visible_nb = neighbor[1] if neighbor[1] in coords else neighbor[2]
                    empty_nb = neighbor[1] if neighbor[1] not in coords else neighbor[2]
                    dx = coords[top][0] - coords[visible_nb][0]
                    dy = coords[top][1] - coords[visible_nb][1]
                    coords[empty_nb] = (coords[top][0] + dx, coords[top][1] + dy)
                    q.append(empty_nb)
                case "outer":
                    if neighbor[1] in coords and neighbor[2] not in coords:
                        dx = coords[neighbor[1]][0] - coords[top][0]
                        dy = coords[neighbor[1]][1] - coords[top][1]
                        coords[neighbor[2]] = (
                            coords[neighbor[1]][0] + dx,
                            coords[neighbor[1]][1] + dy,
                        )
                        q.append(neighbor[2])
                    elif neighbor[1] not in coords and neighbor[2] in coords:
                        dx = (coords[neighbor[2]][0] - coords[top][0]) // 2
                        dy = (coords[neighbor[2]][1] - coords[top][1]) // 2
                        coords[neighbor[1]] = (coords[top][0] + dx, coords[top][1] + dy)
                        q.append(neighbor[1])
                case "off":
                    nname, dx, dy = neighbor[-1], neighbor[1], neighbor[2]
                    if nname in coords:
                        continue
                    coords[nname] = (coords[top][0] + dx, coords[top][1] + dy)
                    q.append(nname)
    return -1


xcoords = bfs([x for x in coords])
print(len(coords), "known of", len(set(m) | set(coords)))
print(len(m["X"]))
for r in m["X"]:
    names = r[1:3] if r[0] != "off" else (r[3],)
    print(r, {n: (n in coords) for n in names})
