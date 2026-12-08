import itertools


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
perms_of_three_ops = set(itertools.product(input_data, repeat=3))
ans_set = set()
for perm in perms_of_three_ops:
    ans = 0
    for op in perm:
        ans = perform_op(ans, op)
    ans_set.add(ans)
print(sum(list(ans_set)))
input_file.close()
