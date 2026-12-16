import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

potions = {
    "x": 0,
    "A": 0,
    "B": 1,
    "C": 3,
    "D": 5
}

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getCreaturePairs(file):
    line = file[0]
    return [list(line[i:i+3]) for i in range(0, len(line), 3)]

file = loadInput(fileName)
creaturePairs = getCreaturePairs(file)
count = 0
for creaturePair in creaturePairs:
    xCount = creaturePair.count("x")
    if xCount == 3:
        continue
    if xCount == 2:
        count += sum([potions[creature] for creature in creaturePair])
    elif xCount == 1:
        count += 2 + sum([potions[creature] for creature in creaturePair])
    else:
        count += 6 + sum([potions[creature] for creature in creaturePair])
print(count)