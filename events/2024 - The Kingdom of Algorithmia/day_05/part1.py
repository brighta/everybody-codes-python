import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getGrid(file):
    grid = []
    for row in file:
        grid.append(map(int, row.rstrip().split(" ")))
    return grid

def rotateGrid(grid):
    return [list(row) for row in zip(*grid)]

def playRound(grid, column):
    player = grid[column].pop(0)
    nextColumn = (column + 1) % len(grid)
    index = 0
    forwards = True
    for clap in range(player):
        if forwards:
            index += 1
            if index >= len(grid[nextColumn]):
                forwards = False
                index += 1
        if not forwards:
            index -= 1
    if forwards:
        grid[nextColumn].insert(index - 1, player)
    else:
        grid[nextColumn].insert(index, player)
    return grid

file = loadInput(fileName)
grid = getGrid(file)
grid = rotateGrid(grid)
for n in range(10):
    grid = playRound(grid, n % len(grid))
    print("{:2}: {}".format(n + 1, "".join(([str(row[0]) for row in grid]))))