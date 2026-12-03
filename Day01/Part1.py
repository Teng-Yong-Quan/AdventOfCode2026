input_file = open("/home/advent-of-code-2026/Day01/advent_of_code_1.txt", "r")
input_data = input_file.read().splitlines()
num_set = set(input_data)
num_count_dict = {x: input_data.count(x) for x in num_set}
sorted_num_count_dict = dict(sorted(num_count_dict.items(),
                                    key=lambda item: item[1], reverse=True))
ans = 1
for i in range(3):
    ans *= int(list(sorted_num_count_dict.keys())[i])
print(ans)
input_file.close()
