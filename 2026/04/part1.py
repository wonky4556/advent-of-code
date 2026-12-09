# Advent of Code 2026 — Day 4, Part 1
# Puzzle: https://adventofcode.com/2026/day/4

# barcode = "rgbrgbrgbr"

with open("_input.txt") as file:
    barcodes = file.read().splitlines()

pattern_totals = 0
for barcode in barcodes:
    for pattern_length in range(1, len(barcode)+1, 1):
        pattern_dict = {}
        isValid = True
        for search_index, pattern in enumerate(barcode):
            mod = search_index%pattern_length
            stored = pattern_dict.get(mod)
            if stored is None:
                pattern_dict[mod] = pattern
                continue

            if stored == "?" and pattern != "?":
                pattern_dict[mod] = pattern
                continue

            if pattern == "?" and stored != "?":
                # this is fine, let's keep it moving
                continue

            if pattern == "?" and stored == "?":
                # this is fine, let's keep it moving
                continue

            if pattern == stored:
                continue
            
            isValid = False
            break
        
        if isValid:
            pattern_totals += pattern_length
            break

print(pattern_totals)



        