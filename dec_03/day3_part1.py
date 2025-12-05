
def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = [line.strip() for line in fobj.readlines()]

    banks = [[int(n) for n in line] for line in lines]

    return banks


if __name__ == "__main__":
    banks = parse_input("input.txt")

    # Largest number will always start with the largest digit that is at least 1 from the end
    # It can't ever be the last digit, because nothing can follow
    # So find the biggest, then the biggest after that to form our joltage

    joltage = 0
    for bank in banks:
        largest_index = 0
        # Find biggest
        for i in range(1, len(bank)-1):
            if bank[i] > bank[largest_index]:
                largest_index = i 
        
        # Find biggest from then on
        next_largest_index = largest_index+1
        for j in range(largest_index+1, len(bank)):
            if bank[j] > bank[next_largest_index]:
                next_largest_index = j 

        biggest = int(str(bank[largest_index]) + str(bank[next_largest_index]))
        joltage += biggest

    print(joltage)


