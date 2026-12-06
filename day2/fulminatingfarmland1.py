input = open("input.txt", "r")

instructions = input.read()

colormap = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'i': 5,
    'v': 6,
}

def calculateDistance(instructions):
    totaldistance = 0
    colorat = 0

    for instruction in instructions:
        if colormap[instruction] > colorat:
            totaldistance += colormap[instruction] - colorat
            colorat = colormap[instruction]
        else:
            totaldistance += (6 - colorat) + colormap[instruction]
            colorat = colormap[instruction]

    return totaldistance

print(calculateDistance(instructions))