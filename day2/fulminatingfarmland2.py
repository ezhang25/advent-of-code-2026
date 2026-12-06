from fulminatingfarmland1 import calculateDistance

input = open("input.txt", "r")

instructions = input.read()
instructioncount = {}

for instruction in instructions:
    instructioncount[instruction] = instructioncount.get(instruction, 0) + 1

r = 'r' * instructioncount.get('r', 0)
o = 'o' * instructioncount.get('o', 0)
y = 'y' * instructioncount.get('y', 0)
g = 'g' * instructioncount.get('g', 0)
b = 'b' * instructioncount.get('b', 0)
i = 'i' * instructioncount.get('i', 0)
v = 'v' * instructioncount.get('v', 0)

bestinstruction = r+v+i+b+g+y+o

print(calculateDistance(bestinstruction))