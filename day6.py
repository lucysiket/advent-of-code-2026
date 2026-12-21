connections = {}
numConnections = {}

with open('day6input.txt', 'r') as file:
    for line in file:
        instruction = line.strip()
        seperated = instruction.replace("-", ",").split(",")
        first = seperated[0]

        for i in range(1, len(seperated)):
            numConnections[first] = numConnections.get(first, 0) + 1
            if connections.get(first, 0) == 0:
                connections[first] = [seperated[i]]
            else:
                connections[first] += [seperated[i]]
        
print(numConnections)
print(connections)

maxNum = -1
best = -1

for num in numConnections:
    if numConnections[num] > maxNum:
        maxNum = numConnections[num]
        best = num

print(best)
