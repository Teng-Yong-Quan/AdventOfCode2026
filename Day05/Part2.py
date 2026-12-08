def perform_op(ans, op):
    if "*" in op:
        ans *= int(op.split("*")[1])
    elif "/" in op:
        ans //= int(op.split("/")[1])
    elif "->" in op:
        ans = int(str(ans).replace(op.split("->")[0], op.split("->")[1]))
    elif "oct" in op:
        ans = int(oct(ans).replace("0o", ""))
    elif "bksp" in op:
        ans //= 10
    else:
        ans = int(op) if ans == 0 else int(str(ans) + op)
    return (ans)


input_file = open("/home/advent-of-code-2026/Day05/advent_of_code_5.txt", "r")
input_data = [x.strip("[").strip("]") for x in input_file.read()
              .splitlines()[0].split(" ")]
ans_lst = [0]
prev_ans_lst = []
all_visited = set()
while ans_lst != prev_ans_lst:
    prev_ans_lst = ans_lst.copy()
    for ans in ans_lst:
        for op in input_data:
            new_ans = perform_op(ans, op)
            if new_ans not in all_visited and new_ans not in ans_lst\
               and new_ans <= 9999:
                ans_lst.append(new_ans)
                all_visited.add(new_ans)
            elif new_ans > 9999 and ans in all_visited and ans not in ans_lst:
                ans_lst.append(ans)

print(sum(ans_lst))
input_file.close()
