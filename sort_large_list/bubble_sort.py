"""
Bubble Sort - Metryki wydajności na dużym zbiorze danych
Sortuje komentarze Reddit z kaggle.csv po kolumnie 'score'

ZADANIE: Zaimplementuj algorytm Bubble Sort w funkcji bubble_sort()
"""

import csv
import time
import tracemalloc
import sys
from pathlib import Path

# Zwiększenie limitu rekursji i rozmiaru pola CSV
sys.setrecursionlimit(10000)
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


def bubble_sort(arr, key='score'):
    """Implementacja algorytmu Bubble Sort (sortowanie bąbelkowe).

    Algorytm:
    1. Przejdź przez listę od początku do końca
    2. Porównuj sąsiednie elementy (arr[j] i arr[j+1])
    3. Jeśli arr[j] > arr[j+1], zamień je miejscami
    4. Powtarzaj kroki 1-3 aż lista będzie posortowana
    5. Optymalizacja: jeśli w danym przebiegu nie było żadnej zamiany,
       lista jest już posortowana - można przerwać

    Argumenty:
        arr: Lista słowników do posortowania
        key: Klucz słownika, po którym sortujemy (domyślnie 'score')

    Zwraca:
        Krotka (posortowana lista, liczba porównań, liczba zamian)

    Przykład użycia:
        arr = [{'score': 5}, {'score': 2}, {'score': 8}]
        sorted_arr, comparisons, swaps = bubble_sort(arr, key='score')
        # sorted_arr = [{'score': 2}, {'score': 5}, {'score': 8}]
    """
    arr = arr.copy()  # Nie modyfikuj oryginalnej listy
    n = len(arr)
    comparisons = 0  # Licznik porównań
    swaps = 0        # Licznik zamian

    # TODO: Zaimplementuj algorytm Bubble Sort
    # Wskazówki:
    # - Użyj dwóch zagnieżdżonych pętli for
    # - Zewnętrzna pętla: for i in range(n)
    # - Wewnętrzna pętla: for j in range(0, n - i - 1)
    # - Porównuj arr[j][key] z arr[j + 1][key]
    # - Przy każdym porównaniu zwiększ comparisons += 1
    # - Przy każdej zamianie zwiększ swaps += 1
    # - Dodaj optymalizację z flagą swapped

    pass  # Usuń tę linię po implementacji

    return arr, comparisons, swaps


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
        'algorithm': 'Bubble Sort',
        'data_size': len(data),
        'time_seconds': end_time - start_time,
        'comparisons': comparisons,
        'swaps': swaps,
        'memory_current_mb': current / 1024 / 1024,
        'memory_peak_mb': peak / 1024 / 1024,
        'is_sorted': all(sorted_data[i][key] <= sorted_data[i+1][key]
                        for i in range(len(sorted_data)-1)) if len(sorted_data) > 1 else True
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

    # Testowanie z różnymi rozmiarami
    test_sizes = [100, 1000, 5000]

    for size in test_sizes:
        print(f"\n>>> Test dla {size:,} rekordów...")
        data = load_data(CSV_FILE, limit=size)

        if len(data) < size:
            print(f"Uwaga: Dostępnych tylko {len(data)} rekordów")

        metrics = measure_performance(data, bubble_sort)
        print_metrics(metrics)

        # Pokaż pierwsze i ostatnie 3 wyniki po sortowaniu
        sorted_data, _, _ = bubble_sort(data)
        print(f"\n  Pierwsze 3 wyniki: {[r['score'] for r in sorted_data[:3]]}")
        print(f"  Ostatnie 3 wyniki: {[r['score'] for r in sorted_data[-3:]]}")


if __name__ == "__main__":
    main()
