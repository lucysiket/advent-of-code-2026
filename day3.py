
# dic that map (row,col) -> true if tree
trees = {}

with open('day3input.txt', 'r') as file:
    row = 0
    for line in file:
        col = 0
        rowContent = line.strip()

        for r in rowContent:
            if r == "#": #tree
                trees[(row, col)] = True

            col += 1
        row += 1

biggestRow, biggestCol = row, col
# very inefficient idea
# look at every position with a tree (as the "top-left")
# and search incrementally for tree corners
squareCount = 0
for (row, col) in trees:

    for i in range(1, 141):
        bottomLeft = trees.get((row+i, col), False)
        topRight = trees.get((row, col+i), False)
        bottomRight = trees.get((row+i, col+i), False)

        if bottomLeft and topRight and bottomRight:
            squareCount += 1

print(squareCount)
        