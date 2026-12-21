import math, itertools

with open('day5input.txt', 'r') as file:
    for line in file:
        instructions = line.strip()
        microwave_instructions = instructions.split(" ")

for index in range(0, len(microwave_instructions)):
    current = microwave_instructions[index]
    microwave_instructions[index] = current[1:len(current)-1]

def toOctal(num):
    if int(num) == 0:
        return 0

    result = ""

    while int(num) != 0:
        remainder = int(num) % 8
        result += str(remainder)
        num = math.floor(int(num) / 8)

    return int(result[::-1])

def pressButtonResult(instruction, displayedValue):
    displayedValue = str(displayedValue)
    number = instruction[1:len(instruction)]

    # [*A]
    if instruction[0] == "*":
        returnVal = str(int(displayedValue) * int(number))

    # [/A]
    elif instruction[0] == "/":
        returnVal = str(math.floor(int(displayedValue) / int(number)))
    
    # [A->B]
    elif "->" in instruction:
        arrowIndex = instruction.index("-")
        a = instruction[0:arrowIndex]
        b = instruction[arrowIndex+2:len(instruction)]
        result = displayedValue.replace(a, b)
        returnVal = result
    
    # [oct]
    elif instruction == "oct":
        returnVal = toOctal(displayedValue)
    
    # [bksp]
    elif instruction == "bksp":
        if len(displayedValue) == 1:
            returnVal = "0"
        else:
            returnVal = displayedValue[0:len(displayedValue)-1]

    # [A]
    elif len(instruction) == 1:
        returnVal = instruction if displayedValue == "0" else displayedValue + instruction

    # Check if this instruction makes it exceed 4 digits
    if len(str(returnVal)) > 4:
        return displayedValue
    else:
        return returnVal

permutations = []
for r in range(0, 8):
    permutations += list(itertools.product(microwave_instructions, repeat=r))

numbers = {}

for permutation in permutations:
    value = "0"
    for instruction in permutation:
        value = pressButtonResult(instruction, value)
    
    numbers[int(value)] = 1

previousNumbers = numbers

# Mark a number with 0 if we have tried applying every instruction to it already
while True:
    newNumbers = numbers.copy()

    for number in numbers:
        if newNumbers[int(number)] != 0:
            for instruction in microwave_instructions:
                result = pressButtonResult(instruction, number)
                newNumbers[int(result)] = newNumbers.get(int(result), 1)
            newNumbers[int(number)] = 0

    numbers = newNumbers

    # Break when applying instructions stops making new numbers
    if previousNumbers == numbers:
        break

    previousNumbers = numbers.copy()

numSum = 0

for num in numbers:
    numSum += int(num)

print(numSum)
#print(numbers)
# keep a list of the sets of instructions that reach a certain number
# then permutate those instructions

