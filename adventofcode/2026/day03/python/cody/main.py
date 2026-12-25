from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution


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
    # same as part 1, but without comments AND we need to do all squares, even
    # rotated. in this diagram, # is the squares that are considered. during
    # size 2, the following squares are considered:
    # #.#   .#..   ..#..  ..#.
    # ...   ...#   .....  #...
    # #.#   #...   #...#  ...#
    #       ..#.   .....  .#..
    #              ..#..

    lines = data.split("\n")
    height = len(lines)
    width = len(lines[0])
    possibleSquares = [[[] for char in range(width)] for line in range(height)]
    print(width, height)

    # list structure:
    # [ (row level)
    #   [ (individual cell inside the row)
    #     [3] (square with number in it, linked to two other cells through
    #   ]      being the exact same object)
    # ]
    y = 0
    x = 0
    squares = 0
    for line in lines:
        for char in line:
            print("")
            print("." + str(x) + str(y))
            if char == "#":
                for possibleSquare in possibleSquares[y][x]:
                    possibleSquare[0] -= 1
                    if possibleSquare[0] == 0:
                        print(possibleSquare)
                        squares += 1

                # add new possible squares to list
                squareSize = 1
                while True:
                    try:
                        square = [3]
                        testVar = 0
                        possibleSquares[y][x+squareSize].append(square)
                        possibleSquares[y+squareSize][x+squareSize].append(square)
                        possibleSquares[y+squareSize][x].append(square)

                        squareSlant = 1
                        while squareSlant <= squareSize:
                            try:
                                square = [3, x, y, squareSize, squareSlant]
                                possibleSquares[y+squareSlant][x+squareSize].append(square)
                                possibleSquares[y+squareSize+squareSlant][x+squareSize-squareSlant].append(square)
                                possibleSquares[y+squareSize][x-squareSlant].append(square)
                                squareSlant += 1
                            except:
                                break

                        squareSize += 1
                    except IndexError:
                        break

                squareSize = 1
                while squareSize <= x:
                    try:
                        squareSlant = 1
                        while squareSlant < squareSize:
                            try:
                                square = [3, x, y, squareSize, -squareSlant]
                                possibleSquares[y+squareSlant][x-squareSize].append(square)
                                possibleSquares[y+squareSize+squareSlant][x-squareSize+squareSlant].append(square)
                                possibleSquares[y+squareSize][x+squareSlant].append(square)
                                squareSlant += 1
                            except:
                                break
                        squareSize += 1
                    except:
                        break


            x += 1
        y += 1
        x = 0
    print(possibleSquares)

    return squares


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", time_solution(part1, data))
    print("Part 2:", time_solution(part2, data))
