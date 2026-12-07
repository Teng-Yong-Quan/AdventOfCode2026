input_file = open("/home/advent-of-code-2026/Day04/advent_of_code_4.txt", "r")
input_data = input_file.read().splitlines()
ans = 0
for line in input_data:
    for i in range(1, len(line) + 1):
        slot = {}
        ok = True
        for j, c in enumerate(line):
            if c == '?':
                continue
            if slot.setdefault(j % i, c) != c:
                ok = False
                break
        if ok:
            ans += i
            break
print(ans)
