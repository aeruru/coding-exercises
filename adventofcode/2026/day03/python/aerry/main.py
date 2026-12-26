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
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
