# Advent of Code 2026 — Day 2, Part 1
# Puzzle: https://adventofcode.com/2026/day/2

with open("_input.txt") as file:
    program = file.read().strip()

colors = "roygbv"

current_position = 0
total_distance = 0

for instruction in program:
    target_position = colors.index(instruction)
    distance = target_position - current_position
    if distance <= 0:
        distance += len(colors)
    # print(instruction, distance)
    total_distance += distance
    current_position = target_position
    
print(total_distance)
