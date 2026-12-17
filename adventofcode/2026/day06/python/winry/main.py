from pathlib import Path
import sys


def part1(data: str):
    # TODO
    return "Not implemented"


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    data = path.read_text(encoding="utf-8")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
