from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


# Identify the three most common IDs in the sample and return them.
def part1(data: str):
    # read the input file
    inputs = data.splitlines() # returns a list of strings

    # Maintain a dictionary of how many times each number appears (keys = each
    # number, value = how many times). For each input, the corresponding
    # dictionary value is incremented. Afterward, a sort will be done through
    # the dictionary to figure out the three most common.
    numberFrequencies = {}

    # go through the inputs one by one and document them
    for input in inputs:
        # find the input in the numberFrequencies list and increment it!
        inputFrequency = 1

        # but first we have to make sure the key actually exists. if it does,
        # create it as a new key-value pair in numberFrequencies. this is why
        # we set inputFrequency to 1, so that we don't have to modify it here
        if input not in numberFrequencies:
            numberFrequencies[input] = 1

        # if the key does exist, increment it, and set the new value to
        # inputFrequency
        else:
            numberFrequencies[input] += 1
            inputFrequency = numberFrequencies[input]


        print(input + " " + str(inputFrequency) + " " + str(numberFrequencies[input]))

    print(numberFrequencies)

    # second pass: go through a sorted version of the frequencies
    ids = []
    for numberFrequency in sorted(numberFrequencies.items(), key=lambda x: x[1], reverse=True):
        # add the id to the list
        ids.append(numberFrequency[0])

        if (len(ids) >= 3): # return if the list is big enough
            print(ids)
            return int(ids[0]) * int(ids[1]) * int(ids[2])

    # backup iteration if we didn't a big list of ids
    print("Something went wrong! " + str(ids))
    total = 1
    for id in ids:
        total *= int(id)
    return total


def part2(data: str):
    # a copy of part 1 with comments removed, and not reversing the array!
    inputs = data.splitlines()
    numberFrequencies = {}

    for input in inputs:
        inputFrequency = 1
        if input not in numberFrequencies:
            numberFrequencies[input] = 1
        else:
            numberFrequencies[input] += 1
            inputFrequency = numberFrequencies[input]

    ids = []
    for numberFrequency in sorted(numberFrequencies.items(), key=lambda x: x[1], reverse=False): # don't reverse! :D
        ids.append(numberFrequency[0])
        if (len(ids) >= 3):
            print(ids)
            return int(ids[0]) * int(ids[1]) * int(ids[2])

    # backup iteration if we didn't a big list of ids
    print("Something went wrong! " + str(ids))
    total = 1
    for id in ids:
        total *= int(id)
    return total


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "input.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
