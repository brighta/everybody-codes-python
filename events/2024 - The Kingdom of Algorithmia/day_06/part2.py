import sys
from collections import Counter

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getTree(file):
    tree = dict()
    for row in file:
        rowParts = row.rstrip().split(":")
        tree[rowParts[0]] = rowParts[1].split(",")
    return tree

def getBranchLengths(tree, branchLengths, node, previous):
    newPrevious = previous.copy()
    newPrevious.append(node)
    if node == "@":
        branchLengths[tuple(newPrevious)] = len(newPrevious)
        return branchLengths
    if not node in tree:
        return branchLengths
    for nextNode in tree[node]:
        branchLengths = getBranchLengths(tree, branchLengths, nextNode, newPrevious)
    return branchLengths

file = loadInput(fileName)
tree = getTree(file)
branchLengths = getBranchLengths(tree, dict(), "RR", [])
counts = Counter(branchLengths.values())
leastCommon = counts.most_common()[-1][0]
path = next((k for k, v in branchLengths.items() if v == leastCommon), None)
print("".join([node[0] for node in path]))