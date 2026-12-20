from typing import Dict

type Node = Coord | Offset | Between


class Coord:
    x: int
    y: int

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y


class Offset:
    x: int
    y: int
    node: str

    def __init__(self, x: int, y: int, node: str):
        self.x = x
        self.y = y
        self.node = node


class Between:
    nodeA: str
    nodeB: str

    def __init__(self, nodeA: str, nodeB: str):
        self.nodeA = nodeA
        self.nodeB = nodeB


m: Dict[str, Node] = {}
with open("input.txt") as file:
    for line in file:
        stripped = line.strip()
        splitline = stripped.split(" ")
        if "at" in stripped:
            x, y = splitline[-1].split(",")
            m[splitline[0]] = Coord(int(x), int(y))
        elif "between" in stripped:
            m[splitline[0]] = Between(splitline[-3], splitline[-1])
        else:
            x, y = splitline[2].split(",")
            node = splitline[-1]
            m[splitline[0]] = Offset(int(x), int(y), node)


def calc_offset(source_coord: Coord, dx: int, dy: int) -> Coord:
    return Coord(source_coord.x + dx, source_coord.y + dy)


def calc_between(coordA: Coord, coordB: Coord) -> Coord:
    distx, disty = coordB.x - coordA.x, coordB.y - coordA.y
    return Coord(coordA.x + (distx // 2), coordA.y + (disty // 2))


def dfs(m: Dict[str, Node], curr: str) -> Coord:
    v = m[curr]
    if isinstance(v, Coord):
        return v
    elif isinstance(v, Offset):
        child_coord = dfs(m, v.node)
        return calc_offset(child_coord, v.x, v.y)
    else:
        coordA = dfs(m, v.nodeA)
        coordB = dfs(m, v.nodeB)
        return calc_between(coordA, coordB)


coord = dfs(m, "SHOVEL")
