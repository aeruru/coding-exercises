from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    # start by turning the elves' map into a list of lines/grid
    # print(data)
    data = data.splitlines()

    # our answer
    total_squares = 0

    # iterate through each character in each line
    for line_index in range(len(data)):
        line = data[line_index]

        for char_index in range(len(line)):
            char = line[char_index]

            # finding a # means this could be the top left corner of a square
            # so check for another hashtag on the same row
            if char == "#":
                # print("found # at " + str(line_index) + ", " + str(char_index))
                for next_index in range(char_index+1, len(line)):
                    next_hashtag = line[next_index]

                    # if we find the top right corner, find the bottom corners
                    if next_hashtag == "#":
                        square_length = next_index - char_index
                        bottom_side = line_index + square_length

                        # print("found another # at " + str(line_index) + ", " + str(
                        #     next_index))
                        # print(square_length, bottom_side)

                        # avoids errors with accessing an undefined index
                        if (line_index + square_length) < len(data):
                            if (
                                    (data[bottom_side][char_index] == "#") &
                                    (data[bottom_side][next_index] == "#")
                            ):
                                total_squares += 1

    return total_squares


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
