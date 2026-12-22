from time import perf_counter_ns


def time_solution(func, data):
    start = perf_counter_ns()
    result = func(data)
    elapsed = perf_counter_ns() - start
    print(f"Time taken: {elapsed / 1_000_000:.6f} ms")
    return result
