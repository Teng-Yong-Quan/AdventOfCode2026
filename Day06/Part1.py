from collections import defaultdict

graph = defaultdict(set)
with open("/home/advent-of-code-2026/Day06/advent_of_code_6.txt") as f:
    for line in f.read().splitlines():
        if not line.strip():
            continue
        a, rest = line.split("-")
        for b in rest.split(","):
            graph[a].add(b)
            graph[b].add(a)
visited = set()
current = {}
new = {}
start = ""
for k, v in graph.items():
    if len(v) == 2:
        start = k
        break
current[start] = 1
while True:
    for k, v in current.items():
        visited.add(k)
        for i in graph[k]:
            if i in visited:
                continue
            if i not in new:
                new[i] = 0
            new[i] += v
    if len(current.keys()) > len(new.keys()):
        break
    current = new
    new = {}
print([x for x, y in current.items() if y == max(current.values())])
