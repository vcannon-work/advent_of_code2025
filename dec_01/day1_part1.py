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

    current = 50
    password = 0
    for direction, amt in clean_lines:
        if direction == "R":
            current = (current + amt) % 100
        else:
            current = (current - amt) % 100

        if current == 0:
            password += 1

    print(password)