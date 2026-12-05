input_file = open("/home/advent-of-code-2026/Day03/advent_of_code_3.txt", "r")
input_data = input_file.read().splitlines()
x, y = len(input_data[0]), len(input_data)
hash_locations = set()
for i, line in enumerate(input_data):
    for j, char in enumerate(line):
        if char == "#":
            hash_locations.add((j, i))
square_count = 0

for hash in hash_locations:
    length = 1
    limit = max(x-hash[0], y-hash[1], hash[0], hash[1])
    a = 1
    while a <= limit:
        b = 0
        while b <= limit:
            if (hash[0] + a, hash[1] + b) in hash_locations and\
               (hash[0] - b, hash[1] + a) in hash_locations and\
               (hash[0] + a - b, hash[1] + a + b) in hash_locations:
                square_count += 1
            b += 1
        a += 1
print(square_count)
input_file.close()
