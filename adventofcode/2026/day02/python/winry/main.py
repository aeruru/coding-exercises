from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution

# given a waypoint color, return its index
def pI(waypoint: str):
    index = 0 # for if waypoint = r
    if waypoint == "o":
        index = 1
    if waypoint == "y":
        index = 2
    if waypoint == "g":
        index = 3
    if waypoint == "b":
        index = 4
    if waypoint == "v":
        index = 5
    return index


def part1(data: str):
    # waypoint string is roygbvroygbv. no extra rainbow waypoints are needed!
    waypoints = "roygbvroygbv"

    # index in program = pI(waypoint_string)
    # function with string input that is basically an enum: r=0, o=1, ... v=5
    # current point starts at pI("r") or 0 in program string
    current_point = 0
    total_distance = 0

    # iterate: for w in program list
    for char in data:
        # from current point, find_index of w in waypoint string
        next_waypoint_index = waypoints.find(char, current_point+1)

        # calculate difference of current point and next w index and add to total
        total_distance += next_waypoint_index - current_point

        # reset current point
        current_point = pI(char)

    # return total
    return total_distance


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
