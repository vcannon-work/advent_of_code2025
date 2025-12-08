def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = fobj.readlines()

    # number of problems
    n = len(lines[0].strip().split())

    # Essentially implementing my own transpose i guess
    problem_list = [[] for _ in range(n)]
    for line in lines:
        line = line.strip().split()
        for j, num in enumerate(line):
            problem_list[j].append(num)

    return problem_list


if __name__ == "__main__":
    problems = parse_input("input.txt")

    total = 0
    for problem in problems:
        op, nums = [problem[-1],  problem[:-1]]

        # One could argue this is cheating
        total += eval(op.join(nums))

    print(total)
            

