import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseInput(file):
    nails = []
    for row in file:
        nails.append(int(row.rstrip()))
    return nails

file = loadInput(fileName)
nails = parseInput(file)
shortestNail = min(nails)
print(sum([nail - shortestNail for nail in nails]))