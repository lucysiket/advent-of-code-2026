barcodes = []

with open('day4input.txt', 'r') as file:
    for line in file:
        barcodes.append(line.strip())

requireInstructions = 0

def getShortestSequenceLength(barcode):
    
    shortestSequenceLength = -1
    # Every end point, for a subsequence starting at 0
    for end in range(0, len(barcode)+1):
        subsequence = barcode[0:end+1]
        isValid = True

        # Every index in the first subsequence
        for index in range(0, len(subsequence)):
            original = subsequence[index]

            chosenLetter = original

            # Checking the index for every other "part" to check it matches
            for part in range(index+len(subsequence), len(barcode), len(subsequence)):
                current = barcode[part]

                if chosenLetter == "?":
                    chosenLetter = current

                if current != chosenLetter and not(current == "?" or chosenLetter == "?"):
                    isValid = False
                    break
            
            if not isValid:
                break

        if isValid:
            shortestSequenceLength = end + 1
            break
            
    return shortestSequenceLength

'''
for barcode in barcodes:
    colourFreq = {}

    for c in barcode:
        if c != "?":
            colourFreq[c] = colourFreq.get(c, 0) + 1
    
    if len(colourFreq) <= 1:
        requireInstructions += 1
        continue
'''

barcode = "".join(barcodes)

requireInstructions += getShortestSequenceLength(barcode)

print(requireInstructions)