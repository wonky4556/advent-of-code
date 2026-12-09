# Advent of Code 2026 — Day 4, Part 1
# Puzzle: https://adventofcode.com/2026/day/4

with open("_input.txt") as file:
    barcodes = file.read().splitlines()
    barcode = "".join(barcodes)

# barcode = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"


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
        print(pattern_length)
        break


        