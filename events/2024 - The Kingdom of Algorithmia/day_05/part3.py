import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]
cache = dict()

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
    global cache
    cacheKey = "{}|{}".format(grid, column)
    if cacheKey in cache:
        return None
    player = grid[column].pop(0)
    nextColumn = (column + 1) % len(grid)
    columnLength = len(grid[nextColumn])
    index = (player - 1) % (2 * columnLength)
    if index >= columnLength:
        index = 2 * columnLength - index
    grid[nextColumn].insert(index, player)
    cache[cacheKey] = grid.copy()
    return grid

file = loadInput(fileName)
grid = getGrid(file)
grid = rotateGrid(grid)
shoutedNumbers = dict()
n = -1
while True:
    n += 1
    grid = playRound(grid, n % len(grid))
    if grid is None:
        print(max(shoutedNumbers.keys()))
        break
    shoutedNumber = int("".join(([str(row[0]) for row in grid])))
    shoutedNumbers[shoutedNumber] = shoutedNumbers.get(shoutedNumber, 0) + 1