from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def part1(data: str):
    # there is a maximum of 8 characters in each barcode. thus, we only have to
    # check barcodes length 2-7—if none of them work, length 8 is needed. if
    # length 2 barcode but both are same, then only length 1 is needed. This can
    # theoretically be further optimized by only testing barcode lengths 4, 5,
    # 6, and 7, and inferring based on there.

    lines = data.split("\n")
    total = 0

    for barcode in lines:
        print(barcode)
        if testBarcode(barcode, 2): total += testBarcode(barcode, 2)
        elif testBarcode(barcode, 3): total += 3
        elif testBarcode(barcode, 4): total += 4
        elif testBarcode(barcode, 5): total += 5
        elif testBarcode(barcode, 6): total += 6
        elif testBarcode(barcode, 7): total += 7
        else: total += 8

    return total


def testBarcode(barcode, length):
    instructions = ["?"]*length
    i = 0
    for char in barcode:
        if char != "?":
            if instructions[i % length] == "?" or instructions[i % length] == char:
                instructions[i % length] = char
            else:
                print(length)
                return False
        i += 1

    print(length, instructions)
    if length == 2:
        if instructions[0] == "?" or instructions[1] == "?" or instructions[0] == instructions[1]:
            return 1
        else: return 2
    return True


def part2(data: str):
    # well we must strip the data of the newlines ig and then run testBarcode()
    # until it works!
    data = data.replace("\n", "")
    print(data)
    testLength = 1
    while testLength < len(data):
        testResults = testBarcode(data, testLength)
        if testResults:
            return testLength
        testLength += 1

    return len(data)


    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
