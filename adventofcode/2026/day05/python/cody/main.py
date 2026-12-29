from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    # DFS button pushing sim (3 button pushes max)
    return sum(DFSButtonPusher(0, data.split(" "), 3))


def DFSButtonPusher(seed, buttons, iterations):
    print("   " * (3-iterations), seed, buttons, iterations)
    if iterations == 0: return {seed}
    totalSet = {seed}
    newSeeds = []
    for button in buttons: totalSet.update(DFSButtonPusher(pushButton(seed, button), buttons, iterations - 1))
    return totalSet


def pushButton(seed, button):
    buttonText = button[1:-1] + " " # the extra padding whitespace ensures checks don't report IndexErrors
    result = seed
    if buttonText == "oct ": result = int(format(seed, "o"))
    elif buttonText == "bksp ": result = int(seed / 10)
    elif buttonText[0] == "*": result = seed*int(buttonText[1])
    elif buttonText[0] == "/": result = int(seed / int(buttonText[1]))
    elif buttonText[1] == "-": result = int(str(seed).replace(buttonText[0], buttonText[3]))
    else: result = seed * 10 + int(buttonText[0])
    if (result > 9999): result = seed # buttons fizzle out like that
    return result


def part2(data: str):
    # BFS button pushing sim (push until nothing remains)
    return sum(BFSButtonPusher(0, data.split(" ")))


def BFSButtonPusher(seed, buttons):
    totalSet = {seed}
    while True:
        print("\n\n\n")
        madeProgress = False
        newSet = totalSet.copy()
        for num in totalSet:
            for button in buttons:
                result = pushButton(num, button)
                print(num, button, result)
                if result not in newSet:
                    madeProgress = True
                    newSet.add(result)
        print(newSet, madeProgress)
        if not madeProgress: return newSet
        totalSet = newSet.copy()



if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
