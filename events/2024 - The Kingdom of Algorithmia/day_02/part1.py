import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def parseInput(file):
    words = file[0].rstrip().split(":")[1].split(",")
    inscriptions = file[2:]
    return words, inscriptions

file = loadInput(fileName)
words, inscriptions = parseInput(file)
for inscription in inscriptions:
    count = 0
    for word in words:
        count += inscription.count(word)
    print(count)