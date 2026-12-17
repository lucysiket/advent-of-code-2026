barcodes = []

with open('day4input.txt', 'r') as file:
    for line in file:
        barcodes.append(line.strip())

requireInstructions = 0

def getShortestSequenceLength(barcode):
    # every possible endpoint of the sequence, index 0 till i
    shortestSequenceLength = -1
    for i in range(0, len(barcode)+1):  # subsequence
        subsequence = barcode[0:i+1]
        print(subsequence)
        isValid = True

        for s in range(0, len(subsequence)):  # subsequence letter
            char = subsequence[s]
            
            chosenLetter = char

            # checking each subsequent letter matches other parts of barcode
            for index in range(s+len(subsequence), len(barcode), len(subsequence)):
                curr = barcode[index]

                if chosenLetter == "?":
                    chosenLetter = curr

                if curr != char:
                    isValid = False

        if isValid:
            shortestSequenceLength = i + 1
            break
            
    return shortestSequenceLength

print(getShortestSequenceLength("??bg?v??"))


for barcode in barcodes:
    colourFreq = {}

    for c in barcode:
        if c != "?":
            colourFreq[c] = colourFreq.get(c, 0) + 1
    
    if len(colourFreq) <= 1:
        requireInstructions += 1
        continue
    
    #requireInstructions += shortestSequenceLength

#print(requireInstructions)