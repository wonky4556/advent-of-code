# Advent of Code 2026 — Day 3, Part 1
# Puzzle: https://adventofcode.com/2026/day/3


with open("_input.txt") as file:
    grid = file.read().splitlines()
# grid = [
#     "#.#.#",
#     ".....",
#     "#.#.#",
#     ".....",
#     "#.#.#",
# ]

number_of_squares = 0

for rowIndex, row in enumerate(grid):
    row_tree_positions = []
    for colIndex, col in enumerate(row):
        if col == "#":
            row_tree_positions.append(colIndex)
    for i, top_left in enumerate(row_tree_positions):
        for top_right in row_tree_positions[i+1:]:
            distance = top_right - top_left

            if rowIndex + distance > len(grid) - 1:
                continue

            if grid[rowIndex+distance][top_left] != "#":
                continue

            if grid[rowIndex+distance][top_right] != "#":
                continue
                
            number_of_squares += 1

print(number_of_squares)
