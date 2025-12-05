
def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = [line.strip() for line in fobj.readlines()]

    fresh = []
    available = []
    reading_available = False
    for line in lines:
        if not len(line):
            reading_available = True 
            continue

        if reading_available:
            available.append(int(line))
        else:

            fresh_range = [int(cap) for cap in line.split("-")]
            fresh.append(fresh_range)

    # sort ranges so smallest is first
    return sorted(fresh, key=lambda range: (range[0], range[1])), available

if __name__ == "__main__":
    fresh, available = parse_input("input.txt")

    fresh_count = 0
    for item in available:
        spoiled = True

        for fresh_low, fresh_high in fresh:
            if fresh_low > item:
                break
            elif item >= fresh_low and item <= fresh_high:
                spoiled = False

        if not spoiled:
            fresh_count += 1

    print(fresh_count)