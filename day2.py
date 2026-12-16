colours = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}

def getColourDistance(start, end):
    startNum = colours[start]
    endNum = colours[end]

    if startNum > endNum:
        return startNum - endNum
    else:
        return 6 - (endNum - startNum)

colourFreq = {}

with open('day2input.txt', 'r') as file:
    for line in file:
        instructions = line.strip()
        distance = 0
        currentColour = "r"

        for nextColour in instructions:
            colourFreq[nextColour] = colourFreq.get(nextColour, 0) + 1
            distance += getColourDistance(nextColour, currentColour)
            currentColour = nextColour

        #print(distance)

currColour = "r"  
distance = 0

while len(colourFreq) != 0:
    # choose instruction moving furthest
    choice = ""
    maxSteps = 0
    for option in colourFreq:
        steps = getColourDistance(option, currColour)

        if steps > maxSteps:
            maxSteps = steps
            choice = option

    colourFreq[choice] -= 1
    distance += maxSteps
    currColour = choice
    if colourFreq[choice] == 0:
        colourFreq.pop(choice, None)
        

print(distance)





        
            




        
            
