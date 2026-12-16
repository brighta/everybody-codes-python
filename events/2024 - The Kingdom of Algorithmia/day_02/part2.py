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
    inscriptions = file[2:]
    return set(words), inscriptions

def getIndicesForWord(string, word):
    indices = set()
    startIndexes = [m.start() for m in finditer(word, string)]
    for startIndex in startIndexes:
        indices.update(list(range(startIndex, startIndex + len(word))))
    return indices

file = loadInput(fileName)
words, inscriptions = parseInput(file)
count = 0
for inscription in inscriptions:
    indices = set()
    for word in words:
        indices.update(getIndicesForWord(inscription, word))
        reverseIndices = getIndicesForWord("".join(reversed(list(inscription))), word)
        indices.update([len(inscription) - 1 - index for index in reverseIndices])
    count += len(indices)
print(count)