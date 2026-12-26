from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    lines = data.split("\n")
    height = len(lines)
    width = len(lines[0])
    possibleSquares = [[[] for char in range(width)] for line in range(height)]
    print(width, height)

    # in order to process the number of squares, we're going to take advantage
    # of shallow copies and a dictionary to store where we're checking for
    # squares. we're going to iterate through each character in each line. if a
    # character is a #, then it contributes to checking new squares and updating
    # previous squares. if it's a ., nothing happens

    # list structure:
    # [ (row level)
    #   [ (individual cell inside the row)
    #     [3] (square with number in it, linked to two other cells through
    #   ]      being the exact same object)
    # ]
    # reference order: [y][x][any][0]

    y = 0
    x = 0
    squares = 0
    for line in lines:
        for char in line:
            print("")
            print("." + str(x) + str(y))
            if char == "#":
                print("#")
                # update current square.
                for possibleSquare in possibleSquares[y][x]:
                    possibleSquare[0] -= 1
                    print(possibleSquare[0])
                    if possibleSquare[0] == 0:
                        squares += 1
                        print("square made!")

                # add new possible squares to list
                for squareSize in range(1, min(width-x, height-y)):
                    square = [3]
                    possibleSquares[y][x+squareSize].append(square)
                    possibleSquares[y+squareSize][x+squareSize].append(square)
                    possibleSquares[y+squareSize][x].append(square)
                    print("  " + str(squareSize))
            x += 1
        y += 1
        x = 0
    print(possibleSquares)

    return squares


def part2(data: str):
    # part 1 but I quit possibleSquares, it is too hard to manage. I'm just
    # going to do a raw check instead of filling possibleSquares out. I will
    # only be checking squares in which the three other vertices are ones I
    # haven't checked yet, which are the ones where the top-right corner is to
    # the right and not above the current point.

    lines = data.split("\n")
    height = len(lines)
    width = len(lines[0])
    print(width, height)

    y = 0
    x = 0
    squares = 0
    for line in lines:
        for char in line:
            print("")
            print("." + str(x) + str(y))
            if char == "#":
                cornerOffsetX = 1
                while True:
                    try:
                        tilesToCheck = [lines[y]              [x+cornerOffsetX],
                                        lines[y+cornerOffsetX][x+cornerOffsetX],
                                        lines[y+cornerOffsetX][x]]
                        if ((tilesToCheck[0] == "#") & (tilesToCheck[1] == "#") & (tilesToCheck[2] == "#")):
                            squares += 1
                            print("square made!", cornerOffsetX)

                        cornerOffsetY = 1
                        while x-cornerOffsetY >= 0:
                            try:
                                tilesToCheck = [lines[y+cornerOffsetY]              [x+cornerOffsetX],
                                                lines[y+cornerOffsetX+cornerOffsetY][x+cornerOffsetX-cornerOffsetY],
                                                lines[y+cornerOffsetX]              [x-cornerOffsetY]]
                                if ((tilesToCheck[0] == "#") & (tilesToCheck[1] == "#") & (tilesToCheck[2] == "#")):
                                    squares += 1
                                    print("square made!", cornerOffsetX, cornerOffsetY)
                                cornerOffsetY += 1
                            except IndexError:
                                break

                        cornerOffsetX += 1
                    except IndexError:
                        break


            x += 1
        y += 1
        x = 0

    return squares


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
