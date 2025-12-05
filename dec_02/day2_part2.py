def parse_input(fname):
    with open(fname, "r") as fobj:
        return [[int(x) for x in range.split("-")] for range in fobj.read().strip().split(",")]

if __name__ == "__main__":
    ranges = parse_input("input.txt")

    # A number like 222222 might be considered invalid by multiple divisions
    # Use a set to avoid duplicates
    invalid = set()
    for id1, id2 in ranges:
        for num in range(id1, id2+1):
            num_string = str(num)
            digits = len(num_string)
            
            # check for chunk sizes from 2 to the number of digits
            for div in range(2, digits+1):
                if not (digits % div):
                    # Need to check all divisors
                    chunk_size = (digits//div)

                    # Initial chunk
                    check = num_string[0:chunk_size]

                    valid = False # Assume invalid 

                    # Check that all chunks are the same, if we ever don't match it is not invalid
                    for ch1 in range(chunk_size, digits, chunk_size):
                        new_check = num_string[ch1:ch1+chunk_size]
                        if new_check != check:
                            valid = True
                            break
                    
                    if not valid:
                        invalid.add(num)

    print(sum(invalid))
