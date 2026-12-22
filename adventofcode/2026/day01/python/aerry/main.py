from pathlib import Path
import sys
import time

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

def sort_part1(data: list[int]) -> list[int]:
    print(sort_part1.__name__)

    frequency = {}
    for i in range(len(data)):
        if data[i] in frequency:
            frequency[data[i]] += 1
        else:
            frequency[data[i]] = 1
    
    sorted_frequencies = list(map(int, frequency.values()))
    sorted_frequencies.sort(reverse=True)
    top3_frequencies = sorted_frequencies[:3]

    print("Top 3 frequencies: ", top3_frequencies)

    filled = 0
    top3_ids = []
    while filled < 3:
        for key, value in frequency.items():
            if value in top3_frequencies:
                top3_ids.append(key)
                filled += 1
    
    print("Top 3 ids: ", top3_ids)

    answer = top3_ids[0] * top3_ids[1] * top3_ids[2]
    return answer

def time_solution(func):
    start = time.perf_counter_ns()
    result = func
    elapsed = time.perf_counter_ns() - start
    print(f"Time taken: {elapsed / 1_000_000:.6f} ms")
    return result

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[2] / "sample.txt"
    
    # read data in as a list of number per line, stripping whitespace
    data = [int(line.strip()) for line in path.read_text(encoding="utf-8").splitlines()]

    print("Input: ", path)
    print("Data: ", data)
    print("")

    print("result: ", time_solution(sort_part1(data)))
    print("")
    print("result: ", time_solution(bubble_sort_part1(data)))
    print("")
    print("result: ", time_solution(bubble_sort_optimized_part1(data)))
    print("")
    print("")
