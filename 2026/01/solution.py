with open('input.txt') as data:
    part1 = 1
    part2 = 1
    IDs = {}
    common_ids = []

    for row in data:
        row = int(row.strip('\n'))
        if row not in IDs:
            IDs[row] = 1

        else:
            IDs[row] += 1

    IDs = dict(sorted(IDs.items(), key=lambda item: item[1], reverse=True))

    for i in range(3):
        common_ids.append(list(IDs.items())[i][0])

    for i in range(3):
        print(i)
        common_ids.append(list(IDs.items())[-(i + 1)][0])

    for num in common_ids[:3]:
        part1 *= num

    for num in common_ids[-3:]:
        part2 *= num

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
