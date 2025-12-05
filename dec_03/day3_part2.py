
def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = [line.strip() for line in fobj.readlines()]

    banks = [[int(n) for n in line] for line in lines]

    return banks


if __name__ == "__main__":
    banks = parse_input("input.txt")

    # Now we need to turn 12 batteries on, so need a more robust approach,
    # but the same logic applies
    joltage = 0
    n = 12
    for bank in banks:

        pos = 0
        batteries = []
        # Loop n times to find the n batteries
        for batteries_left in range(n, 0, -1):
            # This is how far from the end we can go to find this digit
            max_idx = len(bank) - (batteries_left)

            # Find largest in this section
            largest = bank[pos]
            for i in range(pos+1, max_idx+1):
                if bank[i] > largest:
                    pos = i
                    largest = bank[i]
            
            pos += 1
            batteries.append(str(largest))

        joltage += int("".join(batteries))

    print(joltage)


