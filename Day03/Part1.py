input_file = open("/home/advent-of-code-2026/Day03/advent_of_code_3.txt", "r")
input_data = input_file.read().splitlines()
x, y = len(input_data[0]), len(input_data)
hash_locations = set()
for i, line in enumerate(input_data):
    for j, char in enumerate(line):
        if char == "#":
            hash_locations.add((j, i))
square_count = 0


def top_left_square(curr_hash, hash_locations, length):
    top_left_corner = (curr_hash[0] - length, curr_hash[1] - length)
    top_right_corner = (curr_hash[0], curr_hash[1] - length)
    bottom_left_corner = (curr_hash[0] - length, curr_hash[1])
    if top_left_corner in hash_locations and\
       top_right_corner in hash_locations and\
       bottom_left_corner in hash_locations:
        return 1
    return 0


def top_right_square(curr_hash, hash_locations, length):
    top_left_corner = (curr_hash[0], curr_hash[1] - length)
    top_right_corner = (curr_hash[0] + length, curr_hash[1] - length)
    bottom_right_corner = (curr_hash[0] + length, curr_hash[1])
    if top_left_corner in hash_locations and\
       top_right_corner in hash_locations and\
       bottom_right_corner in hash_locations:
        return 1
    return 0


def bottom_left_square(curr_hash, hash_locations, length):
    top_left_corner = (curr_hash[0] - length, curr_hash[1])
    bottom_right_corner = (curr_hash[0], curr_hash[1] + length)
    bottom_left_corner = (curr_hash[0] - length, curr_hash[1] + length)
    if top_left_corner in hash_locations and\
       bottom_right_corner in hash_locations and\
       bottom_left_corner in hash_locations:
        return 1
    return 0


def bottom_right_square(curr_hash, hash_locations, length):
    bottom_right_corner = (curr_hash[0] + length, curr_hash[1] + length)
    top_right_corner = (curr_hash[0] + length, curr_hash[1])
    bottom_left_corner = (curr_hash[0], curr_hash[1] + length)
    if bottom_right_corner in hash_locations and\
       top_right_corner in hash_locations and\
       bottom_left_corner in hash_locations:
        return 1
    return 0


for hash in hash_locations:
    length = 1
    limit = max(x-hash[0], y-hash[1], hash[0], hash[1])
    for i in range(1, limit):
        square_count += top_left_square(hash, hash_locations, length)
        square_count += top_right_square(hash, hash_locations, length)
        square_count += bottom_left_square(hash, hash_locations, length)
        square_count += bottom_right_square(hash, hash_locations, length)
        length += 1
print(square_count//4)
input_file.close()
