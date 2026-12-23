from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


def part1(data: str):
    # the approach here is to essentially iterate through the data and find
    # the distance traveled from the last letter to this letter. the first
    # letter, the letter started from, is always r
    color_nums = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
    total = 0
    last_letter = "r"
    for letter in data:
        # if we just added 6, then we'd end up with 0 instead of 6 sometimes
        total += (color_nums[letter] - color_nums[last_letter] + 5) % 6 + 1
        last_letter = letter
    return total


def part2(data: str):
    # priority: always red first, then violet, then blue, then green, and so on.
    
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
