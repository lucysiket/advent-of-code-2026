colours = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

with open('day2input.txt', 'r') as file:
    for line in file:
        instructions = line.strip()

        distance = 0
        currentColour = "r"

        for nextColour in instructions:
            nextNum = colours[nextColour]
            currNum = colours[currentColour]

            if nextNum > currNum:
                distance += nextNum - currNum
            else:
                distance += 6 - (currNum - nextNum)

            currentColour = nextColour

        print(distance)   




        
            
