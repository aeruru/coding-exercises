from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


# Identify the three most common IDs in the sample and return them.
def part1(data: str):
    # read the input file
    inputs = data.splitlines() # returns a list of strings

    # I'm not sure if this is the most effective way to approach this, but my
    # strategy will be to maintain a dictionary of how many times each number
    # appears (keys = each number, value = how many times), as well as a list
    # (keys = how many times, value = each number). For each input, the
    # corresponding dictionary value is incremented, and a new copy of the input
    # is appended to the corresponding key. Due to fencepost error, the key
    # must be subtracted from by one.
    numberFrequencies = {}
    frequencyNumbers = []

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


        # add the number to frequencyNumbers in the inputFrequency
        # if the list isn't long enough, add a single new list with the selected
        # input frequency to the end of the array
        if len(frequencyNumbers) <= inputFrequency:
            frequencyNumbers.append([input])
        else:
            frequencyNumbers[inputFrequency-1].append(input)


        print(input + " " + str(inputFrequency) + " " + str(frequencyNumbers[inputFrequency-1]))

    print(frequencyNumbers)

    # second pass: go through a reversed section of the array to find 3 unique
    # IDs
    ids = []
    for numbers in reversed(frequencyNumbers):
        # it's a nested list
        for number in numbers:
            # items appear multiple times, so we have to check it isn't already
            # in the list of ids
            if number not in ids:
                ids.append(number)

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
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
