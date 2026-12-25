from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    # TODO
    return "Not implemented"


def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
