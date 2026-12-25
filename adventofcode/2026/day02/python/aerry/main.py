from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution

WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']

def get_waypoint(char: str) -> int:
    return WAYPOINTS.index(char)

def part1(data: str):
    total_distance = 0
    current_waypoint = 0

    print("Input: ", data)
    for char in data.strip():
        next_waypoint = get_waypoint(char)
        distance = next_waypoint - current_waypoint
        # handle wrap arounds if next way point is at the next set of 
        # waypoints
        if (next_waypoint <= current_waypoint):
            distance += len(WAYPOINTS)
        print(f"Current waypoint: {current_waypoint}, Next waypoint: {next_waypoint}, Distance: {distance}")
        total_distance += distance
        current_waypoint = next_waypoint

    return total_distance

def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
