# Advent of Code 2026 — Day 3, Part 2
# Puzzle: https://adventofcode.com/2026/day/3


with open("_input.txt") as file:
    grid = file.read().splitlines()
# grid = [
#     ".#...",
#     "....#",
#     ".....",
#     "#....",
#     "...#.",
# ]

trees = set()
validSquares = 0

for rowIndex, row in enumerate(grid):
    for colIndex, col in enumerate(row):
        if col == "#":
            trees.add((colIndex, rowIndex))

for (tlX, tlY) in trees:
    for (trX, trY) in trees:
        if (tlX, tlY) == (trX, trY):
            continue
        
        if trX > tlX and trY >= tlY:
            #This is a valid case, let's calculate the deltas, apply the offset and see if this is a real tree
            edge = (trX - tlX, trY - tlY)
            offset = (-1*edge[1], edge[0])
            cornerbl = (tlX + offset[0], tlY + offset[1])
            cornerbr = (trX + offset[0], trY + offset[1])

            if cornerbl in trees and cornerbr in trees:
                validSquares += 1
                
print(validSquares)
