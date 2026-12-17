import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getGrid(file):
    grid = []
    grid.append(["." for x in range(len(file[0]) + 1)])
    for row in file:
        grid.append(["."] + list(row.rstrip()) + ["."])
    grid.append(["." for x in range(len(file[0]) + 1)])
    return grid

def dig(grid):
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            cell = grid[y][x]
            newCell = cell
            if cell == "#":
                newCell = "1"
            if cell.isdigit():
                if (
                    grid[y-1][x-1].isdigit() and int(grid[y-1][x-1]) >= int(cell) and
                    grid[y-1][x].isdigit() and int(grid[y-1][x]) >= int(cell) and
                    grid[y-1][x+1].isdigit() and int(grid[y-1][x+1]) >= int(cell) and
                    grid[y][x-1].isdigit() and int(grid[y][x-1]) >= int(cell) and
                    grid[y][x+1].isdigit() and int(grid[y][x+1]) >= int(cell) and
                    grid[y+1][x-1].isdigit() and int(grid[y+1][x-1]) >= int(cell) and
                    grid[y+1][x].isdigit() and int(grid[y+1][x]) >= int(cell) and
                    grid[y+1][x+1].isdigit() and int(grid[y+1][x+1]) >= int(cell)
                ):
                    newCell = "{}".format(int(cell) + 1)
            if cell != newCell:
                grid[y][x] = newCell
                changed = True
    return grid, changed

file = loadInput(fileName)
grid = getGrid(file)
changed = True
while changed:
    grid, changed = dig(grid)
count = 0
for row in grid:
    for cell in row:
        if cell.isdigit():
            count += int(cell)
print(count)