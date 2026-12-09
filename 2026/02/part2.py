from collections import Counter

with open("_input.txt") as file:
    program = file.read().strip()

colors = "roygbv"

remaining = Counter(program)

current_position = 0
total_distance = 0

for _ in range(len(program)):
    best_color = None
    best_distance = 0

    for color, count in remaining.items():
        if count <= 0:
            continue
        
        target_position = colors.index(color)
        distance = target_position - current_position
        if distance <= 0:
            distance += len(colors)
        
        if distance > best_distance:
            best_distance = distance
            best_color = color

    remaining[best_color] -= 1
    current_position = colors.index(best_color)
    total_distance += best_distance
    
    print(best_color, best_distance)

print(total_distance)