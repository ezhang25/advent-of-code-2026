input = open("input.txt", "r")

codes = input.read()
codes = codes.split("\n")

seen = {}

for code in codes:
    seen[code] = seen.get(code, 0) + 1

mostcommon = list(sorted(seen.items(), key=lambda x: -int(x[1])))[0:3]

gizmo = 1
for num in mostcommon:
    gizmo = gizmo * int(num[0])

print(gizmo)
