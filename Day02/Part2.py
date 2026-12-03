input_file = open("/home/advent-of-code-2026/Day02/advent_of_code_2.txt", "r")
input_data = input_file.read().splitlines()[0]
colours = "roygbv"
colours_rearranged = "rvbgyo"
dict_count = {x: input_data.count(x)-1 for x in colours_rearranged}
distance = sum(dict_count.values())*6 + 5*5 + 6
print(distance)
input_file.close()
