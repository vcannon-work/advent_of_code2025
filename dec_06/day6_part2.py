import math

def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = [line.strip('\n') for line in fobj.readlines()]

    # start each problem with the operator
    problem_list = [[op] for op in lines[-1].split()]

    # Every time we see a + or *, increment the problem count
    prob_cnt = -1

    # Walk through the characters as a grid
    for y in range(len(lines[0])):
        if lines[len(lines)-1][y] in ['*', '+']:
            prob_cnt += 1
        num = ""

        # Grab this column
        for x in range(len(lines)-1): # -1 to avoid grabbing the operator as part of a column
            num += lines[x][y]
            
        if num.strip():
            # We check it's not blank (this is the column of spaces separating the problems)
            problem_list[prob_cnt].append(num.strip())

    return problem_list


if __name__ == "__main__":
    problems = parse_input("input.txt")

    total = 0

    for i, problem in enumerate(problems):
        op, nums = [problem[0],  problem[1:]]

        # One could still argue this is cheating
        total += eval(op.join(nums))

    print(total)
            

