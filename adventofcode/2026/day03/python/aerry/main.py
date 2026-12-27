from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run

def print_grid(grid: list[str]):
    print("[ ", end = "")
    for x in range(len(grid[0])):
        print(x, " ", end = "")
    for y in range(len(grid)):
        print()
        print(y, " ", end = "")
        for x in range(len(grid[0])):
            print(grid[y][x], " ", end = "")
    print()

def part1(data: str):
    map_grid = data.splitlines()
    print("map_grid:")
    print_grid(map_grid)

    w = len(map_grid[0])
    h = len(map_grid)

    num_squares = 0
    # for each candidate upper left corner
    for y in range(h - 1):
        for x in range(w - 1):
            if map_grid[y][x] == '#':
                # evaluate possible squares by looking at
                # max size possible at the current x,y position
                max_size = min(w - x, h - y)
                for l in range(1, max_size, 1):
                    if map_grid[y][x + l] == '#' and map_grid[y + l][x] == '#' and map_grid[y + l][x + l] == '#':
                        num_squares += 1

    return num_squares


def part2(data: str):
    map_grid = data.splitlines()
    print("map_grid:")
    print_grid(map_grid)

    w = len(map_grid[0])
    h = len(map_grid)

    num_squares = 0
    # for each candidate upper left corner
    for y in range(h - 1):
        for x in range(w - 1):
            if map_grid[y][x] == '#':
                # evaluate possible squares by looking at
                # max size possible at the current x,y position
                max_horizontal = min(w - x, h - y) - 1
                for l in range(1, max_horizontal + 1, 1):
                    # check for non-rotated squares
                    if map_grid[y][x + l] == '#' and map_grid[y + l][x] == '#' and map_grid[y + l][x + l] == '#':
                        num_squares += 1
                    
                    # check for rotated squares - calculate the 4 points of 
                    # rotated squares based on the current x,y being the top
                    # most corner and checking candiate right-most corners by
                    # x the same incrementing y. Example:
                    #
                    #  _ x _ _
                    #  _ _ _ x
                    #  x _ _ _
                    #  _ _ x _
                    # 
                    # top_corner = (x,y)
                    # right_corner = (x + l, y + v) <-- l < w - x 
                    # bottom_corner = (x + l - v, y + v + l) <-- v < h - y - l
                    # left_corner = (x - v, y + l) <-- v <= x
                    max_vertical = min(x, h - y - l - 1)
                    # print(f"x: {x}, y: {y}, l: {l}, max_v: {max_vertical}")
                    for v in range(1, max_vertical + 1, 1):
                        # print(f"x: {x}, y: {y}, l: {l}, v: {v}, right: ({x + l}, {y + v}), bottom: ({x + l - v}, {y + v + l}), left: ({x - v}, {y + l})")
                        if map_grid[y + v][x + l] == '#' and map_grid[y + v + l][x + l - v] == '#' and map_grid[y + l][x - v] == '#':
                            num_squares += 1


    return num_squares

if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
