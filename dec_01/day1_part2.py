def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = fobj.readlines()
    
    clean_lines = []
    for line in lines:
        line = line.strip()
        clean_line = [line[0], int(line[1:])]
        clean_lines.append(clean_line)

    return clean_lines


if __name__ == "__main__":
    clean_lines = parse_input("input.txt")

    current =  50
    password = 0
    dial_size = 100
    for direction, amt in clean_lines:

        if direction == "R":
            distance_to_0 = (dial_size - current) if (current != 0) else dial_size
            current = (current + amt) % dial_size
        else:
            distance_to_0 = current if (current != 0) else dial_size
            current = (current - amt) % dial_size

        # full rotations obviously work
        password += (amt // dial_size)

        # now check if the remainder is also going to cross or reach 0
        if (amt % dial_size) >= distance_to_0:
            password += 1

    print(password)