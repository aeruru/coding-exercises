from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


def part1(data: str):
    # problem: find 3 highest numbers of IDs in a list input
    # solution: sort descending and retrieve indices 0, 1, and 2 then multiply them
    lines = data.splitlines()

    # turn each line into a list of numbers and add to dictionaries
    frequency_dict = {}

    for line in lines:
        num = int(line)

        # if a number key is already in the dictionary, increment the value
        if num not in frequency_dict:
            frequency_dict[num] = 1
        else:
            frequency_dict[num] += 1
        # print(frequency_dict)

    # sort by descending frequency, then return the product of the first 3 keys
    sorted_frequencies = sorted(frequency_dict, key=frequency_dict.get, reverse=True)
    answer = sorted_frequencies[0] * sorted_frequencies[1] * sorted_frequencies[2]
    # print(sorted_frequencies)

    return answer


def part2(data: str):
    # problem: find 3 lowest numbers of IDs in a list input
    # solution: sort ascending and retrieve indices 0, 1, and 2 then multiply them
    lines = data.splitlines()

    # turn each line into a list of numbers and add to dictionaries
    frequency_dict = {}

    for line in lines:
        num = int(line)

        # if a number key is already in the dictionary, increment the value
        if num not in frequency_dict:
            frequency_dict[num] = 1
        else:
            frequency_dict[num] += 1
        # print(frequency_dict)

    # sort by descending frequency, then return the product of the first 3 keys
    sorted_frequencies = sorted(frequency_dict, key=frequency_dict.get)
    answer = sorted_frequencies[0] * sorted_frequencies[1] * sorted_frequencies[2]
    # print(sorted_frequencies)

    return answer


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
