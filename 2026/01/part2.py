from collections import Counter

file = open("_input.txt", "r")
content = file.readlines()
file.close()

idNumbers = []
for line in content:
    idNumbers.append(int(line.strip()))

idCounts = Counter(idNumbers)

print(idCounts)

id1 = idNumbers[0]
id2 = idNumbers[1]
id3 = idNumbers[2]

for item, count in idCounts.items():
    if count < idCounts[id1]:
        id3 = id2
        id2 = id1
        id1 = item
        continue

    if count < idCounts[id2]:
        id3 = id2
        id2 = item
        continue

    if count < idCounts[id3]:
        id3 = item
        continue

print(id1)
print(id2)
print(id3)

print(id1*id2*id3)