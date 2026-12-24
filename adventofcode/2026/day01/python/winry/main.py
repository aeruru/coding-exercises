from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


def part1(data: str):
    # TODO
    # problem: find 3 highest numbers of IDs in a list input
    # solution: sort and retrieve indices 0, 1, and 2 then multiply them
    print("I'm winry and I'm awesome")
    print(data)
    lines = data.splitlines()
    # turn each line into a list of numbers and add to dictionaries
    # if a number key is already in the dictionary, increment the value
    frequency_dict = {}

    for line in lines:
        num = int(line)
        if num not in frequency_dict:
            frequency_dict[num] = 1
        else:
            frequency_dict[num] += 1
        print(frequency_dict)
        
    return "Not implemented"


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
