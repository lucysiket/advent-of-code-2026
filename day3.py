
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
        # vertical rotate
        left = trees.get((row+i, col-i), False)
        right = trees.get((row+i, col+i), False)
        bottom = trees.get((row+2*i, col), False)

        if left and right and bottom:
            squareCount += 1

    for i in range(1, 141):
        # standard square check
        bottomLeft = trees.get((row+i, col), False)
        topRight = trees.get((row, col+i), False)
        bottomRight = trees.get((row+i, col+i), False)

        if bottomLeft and topRight and bottomRight:
            squareCount += 1

        for j in range(1, 141):
            if j % i == 0:
                # top-left rotate
                topright = trees.get((row+i, col+j), False)
                bottomleft = trees.get((row+j, col-i), False)
                bottomright = trees.get((row+i+j, col+j-i), False)

                if topright and bottomleft and bottomright:
                    squareCount += 1
    
                # top-right rotate
                topleft = trees.get((row+i, col-j), False)
                bottomleft = trees.get((row+i+j, col-j+i), False)
                bottomright = trees.get((row+j, col+i), False)

                if topleft and bottomleft and bottomright:
                    squareCount += 1

print(squareCount)
