input_file = open("/home/advent-of-code-2026/Day02/advent_of_code_2.txt", "r")
input_data = input_file.read().splitlines()[0]
colours = "roygbv"
distance = 0
index = 0
for command in input_data:
    while True:
        index = (index + 1) % len(colours)
        distance += 1
        if colours[index] == command:
            break
print(distance)
input_file.close()
