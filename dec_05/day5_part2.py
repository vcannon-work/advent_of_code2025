
def parse_input(fname):
    with open(fname, "r") as fobj:
        lines = [line.strip() for line in fobj.readlines()]

    fresh = []
    for line in lines:
        if not len(line):
            break
        fresh_range = [int(cap) for cap in line.split("-")]
        fresh.append(fresh_range)


    # sort ranges so smallest is first
    fresh = sorted(fresh, key=lambda range: (range[0], range[1]))

    
    while True:
        # Sometimes we can't just iterate once, because separate ranges might join later...
        # Keep going until we can't extend any more.
        # let's eliminate the overlap in the ranges
        fresh_no_overlap = set()

        for min_low, max_high in fresh:
            # Look at the current range
            
            for cand_low, cand_high in fresh:

                # can we extend to the left
                if cand_low < min_low and (cand_high <= max_high and cand_high >= min_low):
                    min_low = cand_low 

                # can we extend to the right
                if cand_high > max_high and (cand_low <= max_high and cand_low >= min_low):
                    max_high = cand_high 

                # this range is FULLY CONTAINED inside another (extend both left and right)
                if cand_low < min_low and cand_high > max_high:
                    min_low, max_high = cand_low, cand_high

            fresh_no_overlap.add((min_low, max_high))

        fresh_no_overlap = sorted(list(fresh_no_overlap), key=lambda range: (range[0], range[1]))

        # Check if we made any changes
        if fresh == fresh_no_overlap:
            break
        
        # If we did make changes, update fresh and try again
        fresh = fresh_no_overlap


    return sorted(list(fresh_no_overlap), key=lambda range: (range[0], range[1]))


if __name__ == "__main__":
    fresh = parse_input("input.txt")

    fresh_count = 0
    for fresh_low, fresh_high in fresh:
        fresh_count += (fresh_high - fresh_low + 1)

    print(fresh_count)