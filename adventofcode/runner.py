import tomllib
import sys
from pathlib import Path

from timing import time_solution


def run(default_path, part1, part2):
    args = sys.argv[1:]
    if len(args) > 2:
        raise SystemExit("Usage: python main.py [input1 [input2]]")

    path = Path(args[0]) if args else default_path
    text = path.read_text(encoding="utf-8")
    if len(args) == 2 or path.suffix != ".toml":
        text2 = Path(args[1]).read_text(encoding="utf-8") if len(args) == 2 else text
        print("Part 1:", time_solution(part1, text))
        print("Part 2:", time_solution(part2, text2))
        return

    samples = tomllib.loads(text)["samples"]
    if not isinstance(samples, list):
        raise ValueError("Expected a samples array")

    failed = False
    for sample in samples:
        name, part, data = sample["name"], sample["part"], sample["data"]
        if not isinstance(name, str) or not isinstance(data, str):
            raise ValueError("Sample name and data must be strings")
        if type(part) is not int or part not in (1, 2):
            raise ValueError(f"{name}: part must be 1 or 2")

        print(f"{name} (Part {part})")
        solution = part1 if part == 1 else part2
        result = str(time_solution(solution, data))
        print("Answer:", result)
        if "answer" in sample:
            expected = sample["answer"]
            if type(expected) not in (int, str):
                raise ValueError(f"{name}: answer must be an integer or string")
            if result == str(expected):
                print("PASS")
            else:
                print(f"FAIL - expected {str(expected)!r}, got {result!r}")
                failed = True
            print()

    if failed:
        raise SystemExit(1)
