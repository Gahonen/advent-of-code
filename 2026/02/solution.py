def result(waypoints, pattern):
    last_pos = 0        # Latest position of the robot in the pattern
    curr_pos = 0        # Current position of the robot in the pattern
    result = 0          # Returned value of this function
    step = 0            # Counts the amount of waypoints gone through

    while step < len(waypoints):
        for color in range(len(pattern)):
            if waypoints[step] == pattern[color]:
                last_pos = curr_pos
                curr_pos = color
                step += 1
                if last_pos < curr_pos:             # Adds up the distance travelled between current and last move
                    result += curr_pos - last_pos
                elif last_pos == curr_pos:          # If comes back to the same color, adds up the length of the whole pattern
                    result += len(pattern)
                else:                               # Counts a whole round ahead and then subtracts the difference to last_pos
                    result += len(pattern) + curr_pos - last_pos

                # Stops the loop and returns value when all values are gone through
                if step == len(waypoints):
                    return result

with open('input.txt') as data:
    pattern = list('roygbv')        # Pattern the robot follows

    for program in data:
        waypoints = list(program.strip('\n'))       # The given program splitted to a list of waypoints
        sorted_waypoints = list(reversed(pattern))  # The given program splitted and reversed for part 2

        for color in pattern:
            # Moves the red colors to the beginning
            if color == 'r':
                sorted_waypoints.insert(0, sorted_waypoints.pop(sorted_waypoints.index(color)))
            # Removes colors from the reversed list if they are not present in the given program
            if color not in waypoints:
                sorted_waypoints.remove(color)
            # Multiplies a single waypoint by the amount of waypoints that are in the given program
            if sorted_waypoints.count(color) != waypoints.count(color):
                for _ in range(len(color*waypoints.count(color))-1):
                    sorted_waypoints.insert(sorted_waypoints.index(color), color)

        print(f"Part 1: {result(waypoints, pattern)}")
        print(f"Part 2: {result(sorted_waypoints, pattern)}")
