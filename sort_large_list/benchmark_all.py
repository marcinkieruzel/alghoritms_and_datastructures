"""
Benchmark wszystkich algorytmów sortowania
Porównanie metryk wydajności na zbiorze danych kaggle.csv
"""

import csv
import time
import tracemalloc
import sys
from pathlib import Path
import random

# Zwiększenie limitu rekursji i rozmiaru pola CSV
sys.setrecursionlimit(50000)
csv.field_size_limit(sys.maxsize)

CSV_FILE = Path(__file__).parent / "kaggle.csv"


def load_data(filepath, limit=None):
    """Wczytuje dane z pliku CSV.

    Argumenty:
        filepath: Ścieżka do pliku CSV
        limit: Maksymalna liczba wierszy do wczytania (None = wszystkie)

    Zwraca:
        Lista słowników z 'score' jako liczbą całkowitą
    """
    data = []
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            if limit and i >= limit:
                break
            try:
                row['score'] = int(row['score'])
                data.append(row)
            except (ValueError, KeyError):
                continue
    return data


# ============== ALGORYTMY SORTOWANIA ==============

def bubble_sort(arr, key='score'):
    """Bubble Sort - O(n²) - Sortowanie bąbelkowe"""
    arr = arr.copy()
    n = len(arr)
    comparisons = swaps = 0

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j][key] > arr[j + 1][key]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        if not swapped:
            break

    return arr, comparisons, swaps


def insertion_sort(arr, key='score'):
    """Insertion Sort - O(n²) - Sortowanie przez wstawianie"""
    arr = arr.copy()
    n = len(arr)
    comparisons = shifts = 0

    for i in range(1, n):
        current = arr[i]
        current_val = current[key]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j][key] > current_val:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = current

    return arr, comparisons, shifts


def selection_sort(arr, key='score'):
    """Selection Sort - O(n²) - Sortowanie przez wybieranie"""
    arr = arr.copy()
    n = len(arr)
    comparisons = swaps = 0

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j][key] < arr[min_idx][key]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1

    return arr, comparisons, swaps


def merge_sort(arr, key='score'):
    """Merge Sort - O(n log n) - Sortowanie przez scalanie"""
    comparisons = [0]
    merges = [0]

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons[0] += 1
            if left[i][key] <= right[j][key]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        merges[0] += 1
        return result

    def sort(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        return merge(sort(arr[:mid]), sort(arr[mid:]))

    sorted_arr = sort(arr.copy())
    return sorted_arr, comparisons[0], merges[0]


def heap_sort(arr, key='score'):
    """Heap Sort - O(n log n) - Sortowanie przez kopcowanie"""
    arr = arr.copy()
    n = len(arr)
    comparisons = [0]
    swaps = [0]

    def heapify(n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n:
            comparisons[0] += 1
            if arr[left][key] > arr[largest][key]:
                largest = left
        if right < n:
            comparisons[0] += 1
            if arr[right][key] > arr[largest][key]:
                largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            swaps[0] += 1
            heapify(n, largest)

    # Budowanie kopca
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Wyciąganie elementów
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        swaps[0] += 1
        heapify(i, 0)

    return arr, comparisons[0], swaps[0]


def quick_sort(arr, key='score'):
    """Quick Sort - O(n log n) średnio - Sortowanie szybkie"""
    arr = arr.copy()
    comparisons = [0]
    swaps = [0]

    def partition(low, high):
        # Losowy pivot
        pivot_idx = random.randint(low, high)
        arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
        swaps[0] += 1

        pivot = arr[high][key]
        i = low - 1

        for j in range(low, high):
            comparisons[0] += 1
            if arr[j][key] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps[0] += 1

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps[0] += 1
        return i + 1

    def sort(low, high):
        if low < high:
            pi = partition(low, high)
            sort(low, pi - 1)
            sort(pi + 1, high)

    if len(arr) > 1:
        sort(0, len(arr) - 1)

    return arr, comparisons[0], swaps[0]


# ============== BENCHMARKING ==============

def benchmark_algorithm(name, sort_func, data):
    """Wykonuje benchmark pojedynczego algorytmu.

    Argumenty:
        name: Nazwa algorytmu
        sort_func: Funkcja sortująca
        data: Dane do posortowania

    Zwraca:
        Słownik z wynikami benchmarku
    """
    tracemalloc.start()
    start_time = time.perf_counter()

    sorted_data, comparisons, operations = sort_func(data)

    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    is_sorted = all(sorted_data[i]['score'] <= sorted_data[i+1]['score']
                   for i in range(len(sorted_data)-1))

    return {
        'name': name,
        'time': end_time - start_time,
        'comparisons': comparisons,
        'operations': operations,
        'memory_mb': peak / 1024 / 1024,
        'is_sorted': is_sorted
    }


def print_comparison_table(results, data_size):
    """Wyświetla sformatowaną tabelę porównawczą.

    Argumenty:
        results: Lista wyników benchmarków
        data_size: Rozmiar danych testowych
    """
    print("\n" + "=" * 95)
    print(f"  WYNIKI BENCHMARKU - {data_size:,} rekordów")
    print("=" * 95)
    print(f"{'Algorytm':<18} {'Czas (s)':<12} {'Porównania':<15} {'Operacje':<12} {'Pamięć (MB)':<12} {'Poprawny'}")
    print("-" * 95)

    for r in sorted(results, key=lambda x: x['time']):
        valid = '✓' if r['is_sorted'] else '✗'
        print(f"{r['name']:<18} {r['time']:<12.4f} {r['comparisons']:<15,} {r['operations']:<12,} {r['memory_mb']:<12.2f} {valid}")

    print("=" * 95)


def main():
    print(f"Wczytywanie danych z {CSV_FILE}...")

    algorithms = [
        ('Bubble Sort', bubble_sort),
        ('Insertion Sort', insertion_sort),
        ('Selection Sort', selection_sort),
        ('Merge Sort', merge_sort),
        ('Heap Sort', heap_sort),
        ('Quick Sort', quick_sort),
    ]

    # Mały zbiór danych - wszystkie algorytmy
    print("\n" + "#" * 95)
    print("  TEST NA MAŁYM ZBIORZE (1000 rekordów) - Wszystkie algorytmy")
    print("#" * 95)

    data = load_data(CSV_FILE, limit=1000)
    results = []

    for name, func in algorithms:
        print(f"  Uruchamianie {name}...")
        result = benchmark_algorithm(name, func, data)
        results.append(result)

    print_comparison_table(results, len(data))

    # Duży zbiór danych - tylko wydajne algorytmy
    print("\n" + "#" * 95)
    print("  TEST NA DUŻYM ZBIORZE (50,000 rekordów) - Tylko algorytmy O(n log n)")
    print("#" * 95)

    efficient_algorithms = [
        ('Merge Sort', merge_sort),
        ('Heap Sort', heap_sort),
        ('Quick Sort', quick_sort),
    ]

    data = load_data(CSV_FILE, limit=50000)
    results = []

    for name, func in efficient_algorithms:
        print(f"  Uruchamianie {name}...")
        result = benchmark_algorithm(name, func, data)
        results.append(result)

    print_comparison_table(results, len(data))

    # Bardzo duży zbiór danych
    print("\n" + "#" * 95)
    print("  TEST NA BARDZO DUŻYM ZBIORZE (200,000 rekordów) - Algorytmy O(n log n)")
    print("#" * 95)

    data = load_data(CSV_FILE, limit=200000)
    results = []

    for name, func in efficient_algorithms:
        print(f"  Uruchamianie {name}...")
        result = benchmark_algorithm(name, func, data)
        results.append(result)

    print_comparison_table(results, len(data))


if __name__ == "__main__":
    main()
