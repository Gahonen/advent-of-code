# It's slow but it works
with open('input.txt') as data:
    part1 = 0
    part2 = 0
    row = 0
    col = 0
    tree_num = 0
    tree_coords = []

    # Searches the data for trees and saves their coordinates to tree_coords
    for area in data:
        col = 0
        for tree in area:
            if tree == '#':
                tree_coords.append((row, col))
            col += 1
        row += 1

    for tree in tree_coords:
        for tree2 in range(tree_num + 1, len(tree_coords)):
            tree2 = tree_coords[tree2]
            x_distance = tree2[0] - tree[0]     # Calculates the horizontal distance between the two trees
            y_distance = tree2[1] - tree[1]     # Calculates the vertical distance between the two trees
            if tree[0] == tree2[0]:             # If the x value is the same it can be a straight square
                # Checks if there are two trees to complete the square
                if (tree[0] + y_distance, tree[1]) in tree_coords and (tree2[0] + y_distance, tree2[1]) in tree_coords:
                    part1 += 1
                    part2 += 1
            # Distances have to be positive since the other values have already been calculated
            # The x values cannot be the same since it would then be a straight square, not diagonal
            # This one checks if there are two more squares in the same direction dagonal to complete a square
            elif (x_distance > 0 and y_distance > 0 and tree[0] != tree2[0]
                    and (tree[0] + y_distance, tree[1] - x_distance) in tree_coords
                    and (tree2[0] + y_distance, tree2[1] - x_distance) in tree_coords):
                part2 += 1
        tree_num += 1   # Keeps track of the index value of trees

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
