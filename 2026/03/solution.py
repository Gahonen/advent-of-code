with open('input.txt') as data:
    part1 = 0
    part2 = 0
    row = 0
    col = 0
    tree_coords = []

    for area in data:
        col = 0
        for tree in area:
            if tree == '#':
                tree_coords.append((row, col))
            col += 1
        row += 1

    for tree1 in range(len(tree_coords)):
        x1 = tree_coords[tree1]
        for tree2 in range(len(tree_coords)):
            x2 = tree_coords[tree2]
            if x1 <= x2:
                pass
            elif x1[0] == x2[0]:
                side1 = x1[1] - x2[1]
                for tree3 in range(len(tree_coords)):
                    x3 = tree_coords[tree3]
                    if x1 == x3 or x2 == x3:
                        pass
                    elif x1[1] == x3[1]:
                        side2 = x1[0] - x3[0]
                        if side1 == side2:
                            for tree4 in range(len(tree_coords)):
                                x4 = tree_coords[tree4]
                                if x1 == x4 or x2 == x4 or x3 == x4:
                                    pass
                                elif x2[1] == x4[1] and x3[0] == x4[0]:
                                    side3 = x2[0] - x4[0]
                                    if side1 == side2 == side3:
                                        #print(f"SQUARE!!! {x1}, {x2}, {x3}, {x4}")
                                        part1 += 1

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
