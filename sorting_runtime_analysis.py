"""
Sorting Algorithm Runtime Analysis
Author: Eumil Talabador
Student ID: 2025175343
Program: BS Computer Engineering

Benchmarks Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, and Quick Sort
across seven dataset sizes (10 to 50,000) over independent trials per size.
"""

import random
import statistics
import time
import matplotlib.pyplot as plt
from tabulate import tabulate

RANDOM_SEED = 42
SIZES = [10, 100, 200, 1000, 5000, 10000, 50000]
TRIALS = 10


def bubble_sort(arr: list) -> list:
    """Sorts a list in ascending order using Bubble Sort. Time: O(n^2), Space: O(1)."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(arr: list) -> list:
    """Sorts a list in ascending order using Selection Sort. Time: O(n^2), Space: O(1)."""
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(arr: list) -> list:
    """Sorts a list in ascending order using Insertion Sort. Time: O(n^2) avg, O(n) best."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr: list) -> list:
    """Sorts a list in ascending order using Merge Sort. Time: O(n log n), Space: O(n)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    return _merge(left_half, right_half)


def _merge(left: list, right: list) -> list:
    """Merges two sorted lists into one sorted list."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr: list) -> list:
    """Sorts a list in ascending order using 3-way Quick Sort. Time: O(n log n) avg."""
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}


def benchmark(sort_func, arr: list, trials: int = 10) -> tuple[float, float]:
    """Runs sort_func on fresh copies of arr and returns (mean_ms, std_dev_ms)."""
    times_ms = []
    for _ in range(trials):
        arr_copy = arr.copy()
        start = time.perf_counter()
        sort_func(arr_copy)
        end = time.perf_counter()
        times_ms.append((end - start) * 1000.0)

    avg_ms = statistics.mean(times_ms)
    std_ms = statistics.stdev(times_ms) if trials > 1 else 0.0
    return avg_ms, std_ms


def main() -> None:
    # 1. Correctness check
    test_sample = [64, 34, 25, 12, 22, 11, 90]
    expected = sorted(test_sample)
    print("=" * 70)
    print("ALGORITHM CORRECTNESS VERIFICATION")
    print("=" * 70)
    for name, func in ALGORITHMS.items():
        res = func(test_sample.copy())
        status = "PASS" if res == expected else "FAIL"
        print(f"  {name:<16} | {status} | {res}")

    # 2. Run benchmark suite
    random.seed(RANDOM_SEED)
    results = {}

    print("\n" + "=" * 70)
    print(f"RUNNING BENCHMARK SUITE (Seed = {RANDOM_SEED}, Base Trials = {TRIALS})")
    print("=" * 70)
    for n in SIZES:
        dataset = [random.randint(1, 100_000) for _ in range(n)]
        results[n] = {}
        current_trials = 3 if n == 50000 else TRIALS
        print(f"-> Benchmarking n = {n:,} elements...", flush=True)
        for name, func in ALGORITHMS.items():
            print(f"    Running {name} ({current_trials} trials)...", flush=True)
            avg_ms, std_ms = benchmark(func, dataset, trials=current_trials)
            results[n][name] = {"avg": avg_ms, "std": std_ms}

    # 3. Print formatted table
    table_rows = []
    for n in SIZES:
        row = [f"{n:,}"] + [results[n][name]["avg"] for name in ALGORITHMS]
        table_rows.append(row)

    headers = [
        "Input Size (n)",
        "Bubble Sort (ms)",
        "Selection Sort (ms)",
        "Insertion Sort (ms)",
        "Merge Sort (ms)",
        "Quick Sort (ms)",
    ]

    print("\n" + "=" * 90)
    print("AVERAGE EXECUTION TIME ACROSS TRIALS (ms)")
    print("=" * 90)
    print(tabulate(table_rows, headers=headers, floatfmt=".6f", tablefmt="grid"))

    # 4. Print copy-pasteable dictionary for Google Colab
    print("\n--- COPY-PASTE RESULTS DICTIONARY FOR GOOGLE COLAB ---")
    print("results =", repr(results))

    # 5. Plot graphs
    series = {name: [results[n][name]["avg"] for n in SIZES] for name in ALGORITHMS}
    markers = {
        "Bubble Sort": "o",
        "Selection Sort": "s",
        "Insertion Sort": "^",
        "Merge Sort": "D",
        "Quick Sort": "*",
    }

    # Graph 1: All Algorithms
    plt.figure(figsize=(10, 6))
    for name in ALGORITHMS:
        plt.plot(SIZES, series[name], marker=markers[name], linewidth=2, label=name)
    plt.xscale("log")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Average Execution Time (ms)")
    plt.title("Sorting Algorithm Runtime Comparison (All Algorithms)")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("graph1_all_algorithms.png", dpi=150)

    # Graph 2: Fast Algorithms Only
    plt.figure(figsize=(10, 6))
    for name in ["Insertion Sort", "Merge Sort", "Quick Sort"]:
        plt.plot(SIZES, series[name], marker=markers[name], linewidth=2, label=name)
    plt.xscale("log")
    plt.xlabel("Input Size (n)")
    plt.ylabel("Average Execution Time (ms)")
    plt.title("Sorting Algorithm Runtime Comparison (Fast Algorithms)")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("graph2_fast_algorithms.png", dpi=150)

    # Graph 3: Log-Log Scale
    plt.figure(figsize=(10, 6))
    for name in ALGORITHMS:
        plt.plot(SIZES, series[name], marker=markers[name], linewidth=2, label=name)
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Input Size (n) [Log Scale]")
    plt.ylabel("Average Execution Time (ms) [Log Scale]")
    plt.title("Sorting Algorithm Runtime Comparison (Log-Log Scale)")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("graph3_log_log_scaling.png", dpi=150)

    plt.show()


if __name__ == "__main__":
    main()