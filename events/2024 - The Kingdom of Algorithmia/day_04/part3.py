import sys
from statistics import mean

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
minimumStrikes = sys.maxsize
for testNail in nails:
    numberStrikes = sum([abs(nail - testNail) for nail in nails])
    if numberStrikes < minimumStrikes:
        minimumStrikes = numberStrikes
print(minimumStrikes)