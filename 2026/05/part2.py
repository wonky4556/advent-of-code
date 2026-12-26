# Advent of Code 2026 — Day 5, Part 1
# Puzzle: https://adventofcode.com/2026/day/5

import re

# button_text = "[9] [*9] [/2] [1->9] [oct] [bksp]"
button_text = "[0->9] [5] [1->9] [oct] [*7] [bksp] [7] [*9] [/3]"

# Later, replace the sample above with your input:
# with open("_input.txt") as file:
#     button_text = file.read().strip()

buttons = button_text.split()
starting_value = "0"
# max_presses = 3
# expected_sample_sum = 4268

# Goal: sum the distinct values reachable in at most max_presses presses.
# Include the starting value. Buttons can be used more than once.

# First design challenge: model the effect of one button on a displayed value.
# Then decide how to explore sequences while counting each result only once.
# Write your implementation below:
button_patterns = {
    "append":   r"\[(\d+)\]",
    "multiply": r"\[\*(\d+)\]",
    "divide":   r"\[/(\d+)\]",
    "replace":  r"\[(\d+)->(\d+)\]",
    "oct":      r"\[oct\]",
    "bksp":     r"\[bksp\]",
}
operations_set = set()

for button in buttons:
    for key, value in button_patterns.items():
        match = re.fullmatch(value, button)
        if match:
            result = match.groups()
            if len(result) == 0:
                operations_set.add((key, 0))
            elif len(result) == 2:
                operations_set.add((key, result))
            else:
                operations_set.add((key, match.group(1)))
            break

def apply_operation(startingValue, operation):
    operator = operation[0]
    value = operation[1]
    if operator == "append":
        return str(int(startingValue + value))
    elif operator == "multiply":
        return str(int(startingValue) * int(value))
    elif operator == "divide":
        return str(int(startingValue) // int(value))
    elif operator == "replace":
        return startingValue.replace(value[0], value[1])
    elif operator == "oct":
        return oct(int(startingValue))[2:]
    elif operator == "bksp":
        return startingValue[:-1] or "0"
    
    return startingValue


current_values = {starting_value}
all_values = {starting_value}

while current_values:    
    next_values = set()
    for value in current_values:
        for operation in operations_set:
            result = apply_operation(value, operation)
            if int(result) <= 9999:
                next_values.add(result)
    
    new_values = next_values - all_values
    if len(new_values) == 0:
        break
    all_values.update(next_values)
    current_values = next_values        

# print(all_values)
numeric_values = {int(value) for value in all_values}
print(sum(numeric_values))