from collections import defaultdict
from itertools import permutations

PATH = "/home/advent-of-code-2026/Day06/advent_of_code_6.txt"
DIR = {"L": (1, 0), "R": (0, 1)}
ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TARGET = "2026"

# --- symmetric graph ---
graph = defaultdict(set)
with open(PATH) as f:
    for line in f.read().splitlines():
        if not line.strip():
            continue
        a, rest = line.split("-")
        for b in rest.split(","):
            graph[a].add(b)
            graph[b].add(a)

deg = {k: len(v) for k, v in graph.items()}
corners = [k for k, d in deg.items() if d == 2]


def border(start, l_nb, r_nb):
    pos = {start: (0, 0)}
    flip = {"L": "R", "R": "L"}
    remaining = set(corners) - {start}
    # walker: [previous, current, label, (x, y), inward sign]
    a = [start, l_nb, "L", DIR["L"], 1]
    b = [start, r_nb, "R", DIR["R"], 1]
    pos[a[1]], pos[b[1]] = a[3], b[3]
    while True:
        if deg[a[1]] == 2:
            assert deg[b[1]] == 2, "the two sides have different lengths"
            if len(remaining) == 1:
                return pos
            remaining -= {a[1], b[1]}
            for wk in (a, b):
                wk[2] = flip[wk[2]]
                wk[4] = -1
        for wk in (a, b):
            prev, cur, label, (x, y), sign = wk
            nxt = None
            for n in graph[cur]:
                if n == prev:
                    continue
                if deg[n] == 4:             # inner light: opposite type
                    ix, iy = DIR[flip[label]]
                    pos[n] = (x + sign * ix, y + sign * iy)
                else:                       # border light: same type
                    nxt = n
            dx, dy = DIR[label]
            wk[0], wk[1], wk[3] = cur, nxt, (x + dx, y + dy)
            pos[nxt] = wk[3]


def build(start, l_nb, r_nb):
    pos = border(start, l_nb, r_nb)
    w = max(x for x, _ in pos.values())
    at = {p: light for light, p in pos.items()}

    # fill the interior row by row
    for y in range(1, w):
        for x in range(1, w):
            common = graph[at[(x - 1, y)]] & graph[at[(x, y - 1)]]
            light = (common - {at[(x - 1, y - 1)]}).pop()
            assert pos.get(light, (x, y)) == (x, y), \
                "border rule and fill rule disagree"
            pos[light] = (x, y)
            at[(x, y)] = light

    assert len(pos) == len(graph), "build is incomplete or grid is not square"
    return pos, at, w


ax, ay = ANCHORS["1"]
for s in corners:
    for l_nb, r_nb in permutations(graph[s]):     # 2 orderings = mirror image
        pos, at, w = build(s, l_nb, r_nb)
        p1 = pos["1"]
        if all(
            (pos[k][0] - p1[0], pos[k][1] - p1[1])
            == (ANCHORS[k][0] - ax, ANCHORS[k][1] - ay)
            for k in ("2", "3")
        ):
            tx, ty = pos[TARGET]
            print("Part 2:", f"{tx - p1[0] + ax},{ty - p1[1] + ay}")
            print("Part 1:", at[(w // 2, w // 2)])
