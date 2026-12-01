with open('input.txt') as data:
    # part1 = 1 and  part2 = 1 because they are used in multiplication for the result
    part1 = 1
    part2 = 1
    ids = {}            # Used to store and count the amount an ID is present in data
    common_ids = []     # Used to store the 3 most and least common IDs

    for row in data:
        # Removes '\n' from the end and converts the value to integer
        row = int(row.strip('\n'))
        # If ID is new
        if row not in ids:
            ids[row] = 1
        # If ID is already in the dictionary
        else:
            ids[row] += 1

    # Sorts the IDs by the amound of times they appeared in the data
    ids = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))

    for i in range(3):
        # Inserts the 3 most common IDs to the front of the list
        common_ids.insert(0, list(ids.items())[i][0])
        # Appends the 3 least common IDs to the end of the list
        common_ids.append(list(ids.items())[-(i + 1)][0])

    # Multiplies the 3 first values in the list together
    for num in common_ids[:3]:
        part1 *= num

    # Multiplies the 3 last values in the list together
    for num in common_ids[-3:]:
        part2 *= num

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
