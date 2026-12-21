from collections import defaultdict
from itertools import permutations

PATH = "/home/advent-of-code-2026/Day06/advent_of_code_6.txt"
DIR = {"x": (1, 0), "y": (0, 1)}          # x edge: (x, y) -> (x+1, y)
SWAP = {"x": "y", "y": "x"}               # y edge: (x, y) -> (x, y+1)
ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TARGET = "2026"

# Picture: a square, x to the right, y going UP,
# the start corner at (0, 0) bottom left.
# Every light has at most two incoming edges (from the left and from below)
# and two outgoing edges (to the right and up).
#
# Data kept while building (one set per build):
#   into[end] = {"x": start, "y": start}   the stored edges (start, end, type),
#   keyed by end
#   pos[light] = (x, y)   coordinates, worked out from the edge types
#   at[(x, y)] = light    the reverse lookup


def read_graph(path):
    graph = defaultdict(set)
    with open(path) as f:
        for line in f.read().splitlines():
            if not line.strip():
                continue
            a, rest = line.split("-")
            for b in rest.split(","):
                graph[a].add(b)
                graph[b].add(a)
    return graph


def find_corners(graph):
    return [k for k, v in graph.items() if len(v) == 2]


def link(into, pos, start, end, edge_type):
    """Store the edge (start, end, edge_type) and fill in 
    whichever coordinate is missing."""
    into[end][edge_type] = start
    dx, dy = DIR[edge_type]
    if start in pos and end not in pos:
        pos[end] = (pos[start][0] + dx, pos[start][1] + dy)
    elif end in pos and start not in pos:
        pos[start] = (pos[end][0] - dx, pos[end][1] - dy)
    else:
        assert pos[end] == (pos[start][0] + dx, pos[start][1] + dy), \
            "edge disagrees with coordinates"


def walk_border(graph, corners, start, x_nb, y_nb):
    """Walk both sides of the border at the same time 
    and store every border edge,
    plus the edge between each border light and the inner light next to it."""
    into = defaultdict(dict)
    pos = {start: (0, 0)}
    link(into, pos, start, x_nb, "x")
    link(into, pos, start, y_nb, "y")

    remaining = set(corners) - {start}      # the three other corners
    a = [start, x_nb, "x", True]  # [prev, curr, edge type, before the turn]
    b = [start, y_nb, "y", True]
    while True:
        if len(graph[a[1]]) == 2:             # a walker reached a corner
            assert len(graph[b[1]]) == 2, \
                "the two sides have different lengths"
            if len(remaining) == 1:    # only the opposite corner is left: done
                return into, pos
            remaining -= {a[1], b[1]}         # the border turns: swap x and y
            for walker in (a, b):
                walker[2], walker[3] = SWAP[walker[2]], False
        for walker in (a, b):
            prev, cur, edge_type, before_turn = walker
            nxt = None
            for n in graph[cur]:
                if n == prev:
                    continue
                if len(graph[n]) == 4:    # inner light: the other type
                    if before_turn:
                        link(into, pos, cur, n, SWAP[edge_type])
                    else:
                        link(into, pos, n, cur, SWAP[edge_type])
                else:           # next border light: same type
                    nxt = n
            link(into, pos, cur, nxt, edge_type)
            walker[0], walker[1] = cur, nxt


def record(graph, into, pos, light):
    """Work out the types of the outgoing edges of one light."""
    sources = set(into[light].values())    # incoming edges, already stored
    leftovers = []
    for n in graph[light] - sources:       # the outgoing neighbours
        if light in into[n].values():  # the border walk already stored it
            continue
        if "x" in into[n]:  # n's incoming x is taken, so this edge is y
            assert "y" not in into[n]
            link(into, pos, light, n, "y")
        else:
            leftovers.append(n)
    assert len(leftovers) <= 1, "more than one leftover neighbour"
    if leftovers:                                      # the leftover must be x
        link(into, pos, light, leftovers[0], "x")


def fill_columns(graph, into, pos, w):
    """Cascade up each column in increasing y,
    then move on to the next column."""
    for column in range(w):                  # the last column is all border
        lights = sorted((v for v, p in pos.items() if p[0] == column),
                        key=lambda v: pos[v][1])
        assert len(lights) == w + 1, "column has the wrong size"
        for light in lights:
            record(graph, into, pos, light)


def build(graph, corners, start, x_nb, y_nb):
    into, pos = walk_border(graph, corners, start, x_nb, y_nb)
    w = max(x for x, _ in pos.values())
    fill_columns(graph, into, pos, w)
    assert len(pos) == len(graph), "build is incomplete or grid is not square"
    at = {p: v for v, p in pos.items()}
    return pos, at, w


def solve(graph, corners):
    ax, ay = ANCHORS["1"]
    results = []
    for start in corners:
        for x_nb, y_nb in permutations(graph[start]):
            # both orderings = the mirror image
            pos, at, w = build(graph, corners, start, x_nb, y_nb)
            p1 = pos["1"]
            if all(
                (pos[k][0] - p1[0], pos[k][1] - p1[1])
                == (ANCHORS[k][0] - ax, ANCHORS[k][1] - ay)
                for k in ("2", "3")
            ):
                tx, ty = pos[TARGET]
                results.append((at[(w // 2, w // 2)],
                                f"{tx - p1[0] + ax},\
                                {ty - p1[1] + ay}"))
    assert len(results) == 1, \
        f"expected exactly one matching orientation, got {len(results)}"
    return results[0]


if __name__ == "__main__":
    graph = read_graph(PATH)
    corners = find_corners(graph)
    part1, part2 = solve(graph, corners)
    print("Part 1:", part1)
    print("Part 2:", part2)
