from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from runner import run


def create_candidate_instructions(barcode: str, length: int, letter_set: set[str]) -> list[str]:
    print(f"Create candidate instructions - barcode: {barcode}, len: {length}, letter_set: {letter_set}")
    candidate_instructions = []
    for i in range(length):
        if i == 0:
            if barcode[0] == '?':
                for letter in letter_set:
                    candidate_instructions.append(letter)
            else:
                candidate_instructions.append(barcode[0])

            print(f"base case [i: {i}] - candidates: {candidate_instructions}")
            continue
        
        for j in range(len(candidate_instructions)):
            candidate_barcode = candidate_instructions.pop(0)
            if barcode[i] == '?':
                for letter in letter_set:
                    candidate_instructions.append(candidate_barcode + letter)
            else:
                candidate_instructions.append(candidate_barcode + barcode[i])
            
        print(f"[i: {i}] - candidates: {candidate_instructions}")

    return candidate_instructions

def evaluate_instructions(instruction: str, barcode: str) -> bool:
    print(f"Evaluate instruction: {instruction} with barcode: {barcode}")

    i = 0
    while (i < len(barcode)):
        print(f"i: {i}, instruction: {instruction}, barcode: {barcode[i:]}")
        for j in range(len(instruction)):
            if i + j < len(barcode) and barcode[i + j] != '?' and barcode[i + j] != instruction[j]:
                return False
        i += len(instruction)

    return True

def find_min_instructions_for_barcode(barcode: str) -> int:
    print("barcode: ", barcode)
    
    # first find all of the fixed letters in the word
    letter_set = set([c for c in barcode if c != '?'])
    if len(letter_set) == 0:
        print("simple case - no fixed letter always returns instruction len 1")
        return 1

    print("letter_set: ", letter_set)
    for i in range(len(letter_set), len(barcode) + 1):
        candidate_instructions = create_candidate_instructions(barcode, i, letter_set)
        print("len: ", i, ", candidate instructions: ", candidate_instructions)
        for instruction in candidate_instructions:
            if evaluate_instructions(instruction, barcode):
                print(f"instruction: {instruction} with len {i} evaluated to true")
                return i

    raise Exception("no instructions evaluated successfully")

def part1(data: str) -> int:
    total = 0
    for line in data.splitlines():
        line = line.strip()
        total += find_min_instructions_for_barcode(line)
        print()

    return total

def part2(data: str):
    # TODO
    return "Not implemented"


if __name__ == "__main__":
    run(Path(__file__).parents[2] / "sample.toml", part1, part2)
