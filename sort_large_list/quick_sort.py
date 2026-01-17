"""
Quick Sort - Metryki wydajności na dużym zbiorze danych
Sortuje komentarze Reddit z kaggle.csv po kolumnie 'score'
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


class QuickSortCounter:
    """Klasa pomocnicza do śledzenia operacji quick sort."""
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0


def partition(arr, low, high, key, counter):
    """Partycjonuje tablicę wokół pivota z losowym wyborem pivota.

    Argumenty:
        arr: Tablica do partycjonowania
        low: Dolny indeks
        high: Górny indeks
        key: Klucz do porównywania
        counter: Licznik operacji

    Zwraca:
        Indeks pivota po partycjonowaniu
    """
    # TODO: Zaimplementuj funkcję partycjonowania
    # Wskazówki:
    # 1. Wybierz losowy pivot (aby uniknąć najgorszego przypadku):
    #    - pivot_idx = random.randint(low, high)
    #    - Zamień arr[pivot_idx] z arr[high]
    #    - Zwiększ counter.swaps += 1
    #
    # 2. Ustaw pivot = arr[high][key] i i = low - 1
    #
    # 3. Iteruj j od low do high (nie włączając high):
    #    - Zwiększ counter.comparisons += 1
    #    - Jeśli arr[j][key] <= pivot:
    #      - Zwiększ i += 1
    #      - Zamień arr[i] z arr[j]
    #      - Zwiększ counter.swaps += 1
    #
    # 4. Umieść pivot na właściwej pozycji:
    #    - Zamień arr[i + 1] z arr[high]
    #    - Zwiększ counter.swaps += 1
    #    - Zwróć i + 1

    pass  # Usuń tę linię po implementacji

    return low  # Zmień na prawidłową wartość po implementacji


def quick_sort_recursive(arr, low, high, key, counter):
    """Rekurencyjna implementacja quick sort.

    Argumenty:
        arr: Tablica do posortowania
        low: Dolny indeks
        high: Górny indeks
        key: Klucz do sortowania
        counter: Licznik operacji
    """
    # TODO: Zaimplementuj rekurencyjny quick sort
    # Wskazówki:
    # - Warunek: jeśli low < high:
    #   - Znajdź indeks partycji: pivot_idx = partition(arr, low, high, key, counter)
    #   - Rekurencyjnie sortuj lewą część: quick_sort_recursive(arr, low, pivot_idx - 1, key, counter)
    #   - Rekurencyjnie sortuj prawą część: quick_sort_recursive(arr, pivot_idx + 1, high, key, counter)

    pass  # Usuń tę linię po implementacji


def quick_sort(arr, key='score'):
    """Implementacja algorytmu Quick Sort (sortowanie szybkie) z losowym pivotem.

    Argumenty:
        arr: Lista słowników do posortowania
        key: Klucz słownika, po którym sortujemy

    Zwraca:
        Krotka (posortowana lista, liczba porównań, liczba zamian)
    """
    arr = arr.copy()
    counter = QuickSortCounter()

    if len(arr) > 1:
        quick_sort_recursive(arr, 0, len(arr) - 1, key, counter)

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
        'algorithm': 'Quick Sort',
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

    # Quick Sort efektywnie obsługuje większe zbiory danych
    test_sizes = [100, 1000, 10000, 50000]

    for size in test_sizes:
        print(f"\n>>> Test dla {size:,} rekordów...")
        data = load_data(CSV_FILE, limit=size)

        if len(data) < size:
            print(f"Uwaga: Dostępnych tylko {len(data)} rekordów")

        metrics = measure_performance(data, quick_sort)
        print_metrics(metrics)

        # Pokaż pierwsze i ostatnie 3 wyniki po sortowaniu
        sorted_data, _, _ = quick_sort(data)
        print(f"\n  Pierwsze 3 wyniki: {[r['score'] for r in sorted_data[:3]]}")
        print(f"  Ostatnie 3 wyniki: {[r['score'] for r in sorted_data[-3:]]}")


if __name__ == "__main__":
    main()
