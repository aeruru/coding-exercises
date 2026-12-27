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

def part2_simulated(data: str):
    char_list = [c for c in data.strip()]
    print("char_list: ", char_list)

    waypoint_frequencies = [0, 0, 0, 0, 0, 0]
    for c in char_list:
        waypoint_frequencies[get_waypoint(c)] += 1
    print("waypoint_frequencies: ", waypoint_frequencies)

    total_distance = 0
    current_waypoint = 0
    for i in range(len(WAYPOINTS)):
        for j in range(len(WAYPOINTS), 0, -1):
            furthest_waypoint = (current_waypoint + j) % 6
            furthest_frequency = waypoint_frequencies[furthest_waypoint]
            print(f"i: {i}, j: {j}, furthest waypoint: {furthest_waypoint}, furthest freq: {furthest_frequency}")
            if furthest_frequency > 0:
                print("add distance: ", j * furthest_frequency)
                total_distance += j + (6 * (furthest_frequency - 1))

                # update current waypoint and clear out this waypoint's
                # frequency so we can't use it again
                current_waypoint = furthest_waypoint
                waypoint_frequencies[furthest_waypoint] = 0
                break

    print("total distance: ", total_distance)
    return total_distance

# based on cody's observation of that total distance is really 
# just # of instructions * 6 with minor adjustments
def part2_calculated(data:str):
    data = data.strip()
    instruction_length = len(data)
    
    instruction_waypoints = [False] * len(WAYPOINTS)
    for c in data:
        instruction_waypoints[get_waypoint(c)] = True
    
    total_distance = instruction_length * 6
    possible_reduced_distance = 0
    for i in range(len(WAYPOINTS) - 1, 0, -1):
        possible_reduced_distance += 1
        if instruction_waypoints[i]:
            total_distance = total_distance - possible_reduced_distance
            possible_reduced_distance = 0

    return total_distance

if __name__ == "__main__":
    if len(sys.argv) > 2:
        sample1 = Path(sys.argv[1]).read_text(encoding="utf-8")
        sample2 = Path(sys.argv[2]).read_text(encoding="utf-8")
    else:
        base_path = Path(__file__).parents[2]
        sample1 = (base_path / "sample.txt").read_text(encoding="utf-8")
        sample2 = (base_path / "sample2.txt").read_text(encoding="utf-8")

    print("Part 1:", time_solution(part1, sample1))
    print()
    print("Part 2 simmed:", time_solution(part2_simulated, sample2))
    print("Part 2 calced:", time_solution(part2_calculated, sample2))
