def parse_input(fname):
    with open(fname, "r") as fobj:
        return [[int(x) for x in range.split("-")] for range in fobj.read().strip().split(",")]

if __name__ == "__main__":
    ranges = parse_input("input.txt")

    invalid = []
    for id1, id2 in ranges:
        for num in range(id1, id2+1):
            num_string = str(num)
            digits = len(num_string)

            if not (digits % 2):
                # Number of digits is even, could be an invalid ID
                first_half = num_string[0:(digits//2)]
                second_half = num_string[(digits//2):]
                
                if first_half ==second_half:
                    invalid.append(num)

    print(sum(invalid))
