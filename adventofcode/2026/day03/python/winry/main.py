from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    data = data.splitlines()

    # iterate through every character index
    # if #, save the index find the next # in the sequence + save index again
    # then compute the difference and find the row at current index + calc index
    # if there are two hashtags there too, then it's good!
    # don't backwards count!
    # BUT keep iterating even after finding a #
    total_squares = 0

    for line_index in range(len(data)):
        # print(line_index)
        line = data[line_index]
        # print(line)

        for char_index in range(len(line)):
            # print(char_index)
            char = line[char_index]

            if char == "#":
                # print(char)
                for next_index in range(char_index+1, len(line)):
                    next_hashtag = line[next_index]
                    if next_hashtag == "#":
                        square_length = next_index - char_index

                        bottom_side = line_index + square_length
                        print(square_length, bottom_side)
                        if (line_index + square_length) < len(data):
                            if (
                                    (data[bottom_side][line_index] == "#") &
                                    (data[bottom_side][next_index] == "#")
                            ):
                                print(data[bottom_side][line_index])
                                print(data[bottom_side][next_index])
                                total_squares += 1

    return total_squares


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
