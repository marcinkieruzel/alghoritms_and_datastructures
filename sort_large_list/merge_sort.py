"""
Merge Sort - Metryki wydajności na dużym zbiorze danych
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


class MergeSortCounter:
    """Klasa pomocnicza do śledzenia operacji merge sort."""
    def __init__(self):
        self.comparisons = 0
        self.merges = 0


def merge(left, right, key, counter):
    """Scala dwie posortowane tablice.

    Argumenty:
        left: Lewa posortowana tablica
        right: Prawa posortowana tablica
        key: Klucz do porównywania
        counter: Licznik operacji

    Zwraca:
        Scalona posortowana tablica
    """
    result = []
    i = j = 0

    # TODO: Zaimplementuj funkcję scalania (merge)
    # Wskazówki:
    # - Użyj pętli while dopóki oba indeksy (i, j) są w zakresie
    # - Porównuj left[i][key] z right[j][key]
    # - Przy każdym porównaniu zwiększ counter.comparisons += 1
    # - Dodaj mniejszy element do result i zwiększ odpowiedni indeks
    # - Po pętli dodaj pozostałe elementy: result.extend(left[i:]) i result.extend(right[j:])
    # - Na końcu zwiększ counter.merges += 1

    pass  # Usuń tę linię po implementacji

    return result


def merge_sort_recursive(arr, key, counter):
    """Rekurencyjna implementacja merge sort.

    Argumenty:
        arr: Tablica do posortowania
        key: Klucz do sortowania
        counter: Licznik operacji

    Zwraca:
        Posortowana tablica
    """
    # TODO: Zaimplementuj rekurencyjny merge sort
    # Wskazówki:
    # - Warunek bazowy: jeśli len(arr) <= 1, zwróć arr
    # - Znajdź środek tablicy: mid = len(arr) // 2
    # - Rekurencyjnie posortuj lewą połowę: arr[:mid]
    # - Rekurencyjnie posortuj prawą połowę: arr[mid:]
    # - Scal obie połowy używając funkcji merge()

    pass  # Usuń tę linię po implementacji

    return arr


def merge_sort(arr, key='score'):
    """Implementacja algorytmu Merge Sort (sortowanie przez scalanie).

    Argumenty:
        arr: Lista słowników do posortowania
        key: Klucz słownika, po którym sortujemy

    Zwraca:
        Krotka (posortowana lista, liczba porównań, liczba operacji scalania)
    """
    counter = MergeSortCounter()
    sorted_arr = merge_sort_recursive(arr.copy(), key, counter)
    return sorted_arr, counter.comparisons, counter.merges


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

    sorted_data, comparisons, merges = sort_func(data, key)

    end_time = time.perf_counter()

    # Zużycie pamięci
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        'algorithm': 'Merge Sort',
        'data_size': len(data),
        'time_seconds': end_time - start_time,
        'comparisons': comparisons,
        'merge_operations': merges,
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
    print(f"  Operacje scalania:   {metrics['merge_operations']:,}")
    print(f"  Pamięć (bieżąca):    {metrics['memory_current_mb']:.2f} MB")
    print(f"  Pamięć (szczytowa):  {metrics['memory_peak_mb']:.2f} MB")
    print(f"  Poprawnie posortowano: {metrics['is_sorted']}")
    print("=" * 60)


def main():
    print(f"Wczytywanie danych z {CSV_FILE}...")

    # Merge Sort efektywnie obsługuje większe zbiory danych
    test_sizes = [100, 1000, 10000, 50000]

    for size in test_sizes:
        print(f"\n>>> Test dla {size:,} rekordów...")
        data = load_data(CSV_FILE, limit=size)

        if len(data) < size:
            print(f"Uwaga: Dostępnych tylko {len(data)} rekordów")

        metrics = measure_performance(data, merge_sort)
        print_metrics(metrics)

        # Pokaż pierwsze i ostatnie 3 wyniki po sortowaniu
        sorted_data, _, _ = merge_sort(data)
        print(f"\n  Pierwsze 3 wyniki: {[r['score'] for r in sorted_data[:3]]}")
        print(f"  Ostatnie 3 wyniki: {[r['score'] for r in sorted_data[-3:]]}")


if __name__ == "__main__":
    main()
