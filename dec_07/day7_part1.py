

def parse_input(fname):
    with open(fname, "r") as fobj:
        grid = [[ch for ch in line.strip()] for line in fobj.readlines()]
    
    # pad with a first row of dots 
    first_row = ['.'] * len(grid[0])

    grid = [first_row] + grid

    return grid


if __name__ == "__main__":
    grid = parse_input("input.txt")

    # Checking the input reveals that there are no adjacent ^
    # this is good because it's not clear how that would be handled lol
    split_count = 0

    for row in range(1, len(grid)):
        # walk the row
        for col in range(len(grid[0])):
            if grid[row-1][col] == 'S' or grid[row-1][col] == '|':
                # check for split
                if grid[row][col] == '^':
                    split_count += 1

                    # This could normally be an indexing error, but the input has no ^ on the left or right edge thankfully
                    grid[row][col+1] = '|' 
                    grid[row][col-1] = '|' 
                
                else:
                    # continue on our merry way
                    grid[row][col] = '|'

    
    # for row in grid:
    #     print(row)

    print(split_count)
                