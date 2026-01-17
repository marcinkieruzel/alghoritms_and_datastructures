"""
Insertion Sort - Metryki wydajności na dużym zbiorze danych
Sortuje komentarze Reddit z kaggle.csv po kolumnie 'score'

ZADANIE: Zaimplementuj algorytm Insertion Sort w funkcji insertion_sort()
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


def insertion_sort(arr, key='score'):
    """Implementacja algorytmu Insertion Sort (sortowanie przez wstawianie).

    Algorytm (jak układanie kart w ręce):
    1. Zacznij od drugiego elementu (indeks 1)
    2. Zapamiętaj aktualny element (current)
    3. Porównuj go z elementami po lewej stronie
    4. Przesuwaj większe elementy w prawo
    5. Wstaw current na właściwe miejsce
    6. Powtórz dla kolejnych elementów

    Argumenty:
        arr: Lista słowników do posortowania
        key: Klucz słownika, po którym sortujemy (domyślnie 'score')

    Zwraca:
        Krotka (posortowana lista, liczba porównań, liczba przesunięć)

    Przykład użycia:
        arr = [{'score': 5}, {'score': 2}, {'score': 8}]
        sorted_arr, comparisons, shifts = insertion_sort(arr, key='score')
        # sorted_arr = [{'score': 2}, {'score': 5}, {'score': 8}]
    """
    arr = arr.copy()  # Nie modyfikuj oryginalnej listy
    n = len(arr)
    comparisons = 0  # Licznik porównań
    shifts = 0       # Licznik przesunięć

    # TODO: Zaimplementuj algorytm Insertion Sort
    # Wskazówki:
    # - Pętla zewnętrzna: for i in range(1, n)
    # - Zapamiętaj current = arr[i] oraz current_val = current[key]
    # - j = i - 1 (indeks do porównywania w lewo)
    # - Pętla wewnętrzna: while j >= 0 and arr[j][key] > current_val
    # - W pętli: przesuń arr[j] na arr[j+1], zwiększ shifts, zmniejsz j
    # - Przy każdym porównaniu zwiększ comparisons += 1
    # - Po pętli: arr[j + 1] = current

    pass  # Usuń tę linię po implementacji

    return arr, comparisons, shifts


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

    sorted_data, comparisons, shifts = sort_func(data, key)

    end_time = time.perf_counter()

    # Zużycie pamięci
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        'algorithm': 'Insertion Sort',
        'data_size': len(data),
        'time_seconds': end_time - start_time,
        'comparisons': comparisons,
        'shifts': shifts,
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
    print(f"  Liczba przesunięć:   {metrics['shifts']:,}")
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

        metrics = measure_performance(data, insertion_sort)
        print_metrics(metrics)

        # Pokaż pierwsze i ostatnie 3 wyniki po sortowaniu
        sorted_data, _, _ = insertion_sort(data)
        print(f"\n  Pierwsze 3 wyniki: {[r['score'] for r in sorted_data[:3]]}")
        print(f"  Ostatnie 3 wyniki: {[r['score'] for r in sorted_data[-3:]]}")


if __name__ == "__main__":
    main()
