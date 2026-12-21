import sys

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

def read_barcodes(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    path = sys.argv[1]
    for barcode in read_barcodes(path):
        print(getShortestSequenceLength(barcode))