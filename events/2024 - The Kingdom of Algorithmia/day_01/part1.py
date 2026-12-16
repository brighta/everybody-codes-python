import sys

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

potions = {
    "A": 0,
    "B": 1,
    "C": 3
}

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

file = loadInput(fileName)
count = 0
for creature in list(file[0]):
    count += potions[creature]
print(count)