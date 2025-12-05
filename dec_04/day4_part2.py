
def parse_input(fname):
    # Let's not deal with indexing problems, we will just pad the grid
    with open(fname, "r") as fobj:
        lines = [line.strip() for line in fobj.readlines()]

    # Assume all are same length (reasonable)
    width = len(lines[0])
    height = len(lines)
    buffer = ['.' for x in range(width+2)]

    grid = [buffer]

    for line in lines:
        row = ['.']
        row.extend(list(line))
        row.append('.')
        grid.append(row)

    grid.append(buffer)
    
    # This produces the original grid, but with a buffer of '.' all around it
    return width, height, grid


if __name__ == "__main__":
    width, height, grid = parse_input("input.txt")


    # We iterate until we can't remove
    accessible = 0
    while True:
        rolls_to_remove = []
        for x in range(1, width+1):
            for y in range(1, height+1):
                # Only care about rolls of paper (@)
                if grid[x][y] == ".":
                    continue

                # now we need to look at all 8 surrounding positions
                rolls = 0
                for i in range(x-1, x+2):
                    for j in range(y-1, y+2):
                        if grid[i][j] == '@':
                            rolls += 1
                if rolls <= 4:
                    # I check <= 4 because I compare this spot to itself, adds one to the roll count
                    accessible += 1
                    rolls_to_remove.append([x, y])

        if not rolls_to_remove:
            break

        # Now we remove all accessible rolls
        for x_coord, y_coord in rolls_to_remove:
            grid[x_coord][y_coord] = '.'

    print(accessible)

        

