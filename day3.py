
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
        for j in range(0, 141):
            if not(i == 0 and j == 0):
                a = trees.get((row+i, col+j), False)
                b = trees.get((row+i-j, col+j+i), False)
                c = trees.get((row-j, col+i), False)

                if a and b and c:
                    squareCount += 1

print(squareCount)
