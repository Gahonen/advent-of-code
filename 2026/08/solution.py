with open('input.txt') as data:
    part1 = ""
    part2 = ""
    seed = ""
    pw_start = 0
    pw_len = 0

    for row in data:
        row = row.lower().strip('\n')
        if 'seed' in row:
            seed = row.split(': ', 1)[1]
        elif 'start' in row:
            pw_start = int(row.split(': ', 1)[1])
        elif 'length' in row:
            pw_len = int(row.split(': ', 1)[1])

    n = 0
    while pw_start + pw_len > len(seed):
        seed = seed + seed[n - 1 : n + n - 1][::-1]
        n += 1

    part1 = seed[pw_start - 1 : pw_start + pw_len - 1]

    print(f"Part 1: {part1}")
    #print(f"Part 2: {part2}")
