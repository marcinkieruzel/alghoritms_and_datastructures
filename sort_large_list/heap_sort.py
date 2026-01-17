"""
Heap Sort - Metryki wydajności na dużym zbiorze danych
Sortuje komentarze Reddit z kaggle.csv po kolumnie 'score'
"""

import csv
import time
import tracemalloc
import sys
from pathlib import Path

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


class HeapSortCounter:
    """Klasa pomocnicza do śledzenia operacji heap sort."""
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0


def heapify(arr, n, i, key, counter):
    """Przekształca poddrzewo o korzeniu i w kopiec maksymalny.

    Argumenty:
        arr: Tablica do przekształcenia
        n: Rozmiar kopca
        i: Indeks korzenia poddrzewa
        key: Klucz do porównywania
        counter: Licznik operacji
    """
    largest = i
    left = 2 * i + 1   # Lewy potomek
    right = 2 * i + 2  # Prawy potomek

    # TODO: Zaimplementuj funkcję heapify
    # Wskazówki:
    # - Sprawdź czy lewy potomek (left < n) jest większy od korzenia
    #   - Jeśli tak, ustaw largest = left
    #   - Zwiększ counter.comparisons += 1
    # - Sprawdź czy prawy potomek (right < n) jest większy od largest
    #   - Jeśli tak, ustaw largest = right
    #   - Zwiększ counter.comparisons += 1
    # - Jeśli largest != i:
    #   - Zamień arr[i] z arr[largest]
    #   - Zwiększ counter.swaps += 1
    #   - Rekurencyjnie wywołaj heapify dla largest

    pass  # Usuń tę linię po implementacji


def heap_sort(arr, key='score'):
    """Implementacja algorytmu Heap Sort (sortowanie przez kopcowanie).

    Argumenty:
        arr: Lista słowników do posortowania
        key: Klucz słownika, po którym sortujemy

    Zwraca:
        Krotka (posortowana lista, liczba porównań, liczba zamian)
    """
    arr = arr.copy()
    n = len(arr)
    counter = HeapSortCounter()

    # TODO: Zaimplementuj algorytm Heap Sort
    # Wskazówki:
    # 1. Zbuduj kopiec maksymalny (max-heap):
    #    - Iteruj od n // 2 - 1 do 0 (włącznie)
    #    - Dla każdego i wywołaj heapify(arr, n, i, key, counter)
    #
    # 2. Wyciągaj elementy z kopca:
    #    - Iteruj od n - 1 do 0 (nie włączając 0)
    #    - Zamień arr[0] z arr[i] (przenieś max na koniec)
    #    - Zwiększ counter.swaps += 1
    #    - Wywołaj heapify(arr, i, 0, key, counter) dla zmniejszonego kopca

    pass  # Usuń tę linię po implementacji

    return arr, counter.comparisons, counter.swaps


def measure_performance(data, sort_func, key='score'):
    """Mierzy wydajność algorytmu sortowania.

    Argumenty:
        data: Lista do posortowania
        sort_func: Funkcja sortująca
        key: Klucz do sortowania

    Zwraca:
        Słownik z metrykami wydajności
    """
    # Śledzenie pamięci
    tracemalloc.start()

    # Pomiar czasu
    start_time = time.perf_counter()

    sorted_data, comparisons, swaps = sort_func(data, key)

    end_time = time.perf_counter()

    # Zużycie pamięci
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        'algorithm': 'Heap Sort',
        'data_size': len(data),
        'time_seconds': end_time - start_time,
        'comparisons': comparisons,
        'swaps': swaps,
        'memory_current_mb': current / 1024 / 1024,
        'memory_peak_mb': peak / 1024 / 1024,
        'is_sorted': all(sorted_data[i][key] <= sorted_data[i+1][key]
                        for i in range(len(sorted_data)-1))
    }


def print_metrics(metrics):
    """Wyświetla sformatowane metryki wydajności."""
    print("\n" + "=" * 60)
    print(f"  {metrics['algorithm']} - Metryki wydajności")
    print("=" * 60)
    print(f"  Rozmiar danych:      {metrics['data_size']:,} rekordów")
    print(f"  Czas:                {metrics['time_seconds']:.4f} sekund")
    print(f"  Liczba porównań:     {metrics['comparisons']:,}")
    print(f"  Liczba zamian:       {metrics['swaps']:,}")
    print(f"  Pamięć (bieżąca):    {metrics['memory_current_mb']:.2f} MB")
    print(f"  Pamięć (szczytowa):  {metrics['memory_peak_mb']:.2f} MB")
    print(f"  Poprawnie posortowano: {metrics['is_sorted']}")
    print("=" * 60)


def main():
    print(f"Wczytywanie danych z {CSV_FILE}...")

    # Heap Sort efektywnie obsługuje większe zbiory danych
    test_sizes = [100, 1000, 10000, 50000]

    for size in test_sizes:
        print(f"\n>>> Test dla {size:,} rekordów...")
        data = load_data(CSV_FILE, limit=size)

        if len(data) < size:
            print(f"Uwaga: Dostępnych tylko {len(data)} rekordów")

        metrics = measure_performance(data, heap_sort)
        print_metrics(metrics)

        # Pokaż pierwsze i ostatnie 3 wyniki po sortowaniu
        sorted_data, _, _ = heap_sort(data)
        print(f"\n  Pierwsze 3 wyniki: {[r['score'] for r in sorted_data[:3]]}")
        print(f"  Ostatnie 3 wyniki: {[r['score'] for r in sorted_data[-3:]]}")


if __name__ == "__main__":
    main()
