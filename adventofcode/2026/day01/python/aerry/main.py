from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from timing import time_solution

def bubble_sort_optimized_part1(data: list[int]) -> list[int]:
    print(bubble_sort_optimized_part1.__name__)

    frequency = {}
    for i in range(len(data)):
        if data[i] in frequency:
            frequency[data[i]] += 1
        else:
            frequency[data[i]] = 1
    
    sorted_frequency = list(frequency.items())
    # print("Sorted frequencies: ", sorted_frequency)

    for i in range(len(sorted_frequency)):
        # print(f"i: {i}")
        if i == 0:
            continue
        current = i
        for j in range(min(i,3), 0, -1):
            # print(f"Current: {current}, j: {j}, sorted_frequency: {sorted_frequency}")
            if sorted_frequency[current][1] > sorted_frequency[j-1][1]:
                temp = sorted_frequency[j-1]
                sorted_frequency[j-1] = sorted_frequency[current]
                sorted_frequency[current] = temp
                current = j-1
            else:
                break

    print("Top 3 frequencies: ", [freq for _, freq in sorted_frequency[:3]])

    top3_ids = [id for id, _ in sorted_frequency[:3]]
    print("Top 3 ids: ", top3_ids)

    answer = top3_ids[0] * top3_ids[1] * top3_ids[2]
    return answer

def bubble_sort_part1(data: list[int]) -> list[int]:
    print(bubble_sort_part1.__name__)

    frequency = {}
    for i in range(len(data)):
        if data[i] in frequency:
            frequency[data[i]] += 1
        else:
            frequency[data[i]] = 1
    
    sorted_frequency = list(frequency.items())
    for i in range(len(sorted_frequency)):
        if i == 0:
            continue
        for j in range(i, 0, -1):
            if sorted_frequency[j][1] > sorted_frequency[j-1][1]:
                temp = sorted_frequency[j-1]
                sorted_frequency[j-1] = sorted_frequency[j]
                sorted_frequency[j] = temp

    print("Top 3 frequencies: ", [freq for _, freq in sorted_frequency[:3]])

    top3_ids = [id for id, _ in sorted_frequency[:3]]
    print("Top 3 ids: ", top3_ids)

    answer = top3_ids[0] * top3_ids[1] * top3_ids[2]
    return answer

def sort_part1_and_part2(data: list[int]) -> (int, int):
    print(sort_part1_and_part2.__name__)

    frequency = {}
    for i in range(len(data)):
        if data[i] in frequency:
            frequency[data[i]] += 1
        else:
            frequency[data[i]] = 1
    
    sorted_frequencies = list(map(int, frequency.values()))
    sorted_frequencies.sort(reverse=True)
    top3_frequencies = sorted_frequencies[:3]
    bottom3_frequencies = sorted_frequencies[-3:]

    print("Top 3 frequencies: ", top3_frequencies)
    print("Bottom 3 frequencies: ", bottom3_frequencies)

    top3_ids = []
    bottom3_ids = []
    for key, value in frequency.items():
        if len(top3_ids) < 3:
            if value in top3_frequencies:
                top3_ids.append(key)
        if len(bottom3_ids) < 3:
            if value in bottom3_frequencies:
                bottom3_ids.append(key)
    
    print("Top 3 ids: ", top3_ids)
    print("Bottom 3 ids: ", bottom3_ids)

    part1_answer = top3_ids[0] * top3_ids[1] * top3_ids[2]
    part2_answer = bottom3_ids[0] * bottom3_ids[1] * bottom3_ids[2]
    answer = (part1_answer, part2_answer)

    print("Answer: ", answer)
    return answer

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    
    # read data in as a list of number per line, stripping whitespace
    data = [int(line.strip()) for line in path.read_text(encoding="utf-8").splitlines()]

    print("Input: ", path)
    print("Data: ", data)
    print("")

    print("result: ", time_solution(sort_part1_and_part2, data))
    print("")
    print("result: ", time_solution(bubble_sort_part1, data))
    print("")
    print("result: ", time_solution(bubble_sort_optimized_part1, data))
    print("")
    print("")
