input_file = open("/home/advent-of-code-2026/Day04/advent_of_code_4.txt", "r")
input_data = ''.join(input_file.read().splitlines())
ans = 0
for i in range(1, len(input_data) + 1):
    slot = {}
    ok = True
    for j, c in enumerate(input_data):
        if c == '?':
            continue
        if slot.setdefault(j % i, c) != c:
            ok = False
            break
    if ok:
        ans += i
        break
print(ans)
