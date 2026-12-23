import sys
from collections import Counter

if len(sys.argv) != 2:
    sys.exit("Please enter the file name for the input file.")

fileName = sys.argv[1]

cache = dict()

def loadInput(fileName):
    with open(fileName) as file:
        return file.readlines()

def getTree(file):
    tree = dict()
    for row in file:
        rowParts = row.rstrip().split(":")
        tree[rowParts[0]] = rowParts[1].split(",")
    return tree

def getPathsFrom(tree, node):
    global cache
    if node in cache:
        return cache[node]
    if node == "@":
        return [("@",)]
    if node not in tree:
        return []
    subPaths = []
    for nextNode in tree[node]:
        if nextNode in ["ANT", "BUG"]:
            continue
        subPaths.extend(getPathsFrom(tree, nextNode))
    paths = tuple((node,) + subPath for subPath in subPaths)
    cache[node] = paths
    return paths

file = loadInput(fileName)
tree = getTree(file)
paths = getPathsFrom(tree, "RR")
counts = Counter(map(len, paths))
leastCommon = counts.most_common()[-1][0]
path = next((k for k, v in [(path, len(path)) for path in paths] if v == leastCommon), None)
print("".join([node[0] for node in path]))