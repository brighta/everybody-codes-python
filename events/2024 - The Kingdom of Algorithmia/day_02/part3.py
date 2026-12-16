import sys
from re import finditer

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseInput(file):
    words = file[0].rstrip().split(":")[1].split(",")
    inscription = [list(line.rstrip()) for line in file[2:]]
    return set(words), inscription

def getIndicesForWord(string, word):
    indices = set()
    startIndexes = [m.start() for m in finditer(word, string)]
    for startIndex in startIndexes:
        indices.update(list(range(startIndex, startIndex + len(word))))
    return indices

file = loadInput(fileName)
words, inscription = parseInput(file)
coordinates = set()
for word in words:
    for y in range(len(inscription)):
        row = "".join(inscription[y])
        row += row[:len(word) - 1]
        indices = getIndicesForWord(row, word)
        for index in indices:
            x = index
            if index >= len(inscription[y]):
                x -= len(inscription[y])
            coordinates.add((x, y))
        reverseIndices = getIndicesForWord("".join(reversed(list(row))), word)
        indices = [len(row) - 1 - index for index in reverseIndices]
        for index in indices:
            x = index
            if index >= len(inscription[y]):
                x -= len(inscription[y])
            coordinates.add((x, y))
    for x in range(len(inscription[0])):
        column = "".join([inscription[y][x] for y in range(len(inscription))])
        indices = getIndicesForWord(column, word)
        for index in indices:
            coordinates.add((x, index))
        reverseIndices = getIndicesForWord("".join(reversed(list(column))), word)
        indices = [len(column) - 1 - index for index in reverseIndices]
        for index in indices:
            coordinates.add((x, index))
print(len(coordinates))