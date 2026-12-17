barcodes = []

with open('day4input.txt', 'r') as file:
    for line in file:
        barcodes.append(line.strip())

requireInstructions = 0

for barcode in barcodes:
    print(barcode)
    colourFreq = {}

    for c in barcode:
        colourFreq[c] = colourFreq.get(c, 0) + 1
    
    if len(colourFreq) <= 1:
        requireInstructions += 1
