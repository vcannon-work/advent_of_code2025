from collections import defaultdict

def parse_input(fname):
    with open(fname, "r") as fobj:
        grid = [[ch for ch in line.strip()] for line in fobj.readlines()]

    for row in range(1, len(grid)):
        # walk the row
        for col in range(len(grid[0])):
            if grid[row-1][col] == 'S':
                grid[row-1][col] = '|'
                
            if grid[row-1][col] == '|':
                # check for split
                if grid[row][col] == '^':

                    # This could normally be an indexing error, but the input has no ^ on the left or right edge thankfully
                    grid[row][col+1] = '|' 
                    grid[row][col-1] = '|' 
                
                else:
                    # continue on our merry way
                    grid[row][col] = '|'

    return grid

# Sigh, looks like we need memoization here too
memo = dict()

# recursive solution feels good here
def find_paths(tree, ridx, cidx):
    if (ridx, cidx) in memo:
        return memo[(ridx, cidx)]

    # at bottom
    if ridx == (len(tree)-1):
        paths = 1
    
    # thing below is a pipe, no split
    elif tree[ridx+1][cidx] == '|':
        paths = find_paths(tree, ridx+1, cidx)
    
    elif tree[ridx+1][cidx-1] == '|' and tree[ridx+1][cidx+1] == '|':
        paths = find_paths(tree, ridx+1, cidx-1) + find_paths(tree, ridx+1, cidx+1)
    
    else:
        raise Exception("Error, how did we get here?")
    
    memo[(ridx, cidx)] = paths
    return paths
    


if __name__ == "__main__":
    grid = parse_input("input.txt")

    #  start is exact middle
    paths = find_paths(grid, 0, len(grid[0])//2)

    print(paths)

                