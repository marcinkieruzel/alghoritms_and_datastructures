# Sortowanie dużych zbiorów danych

## Opis zadania

Twoim zadaniem jest zaimplementowanie algorytmów sortowania, które będą sortować duży zbiór danych (komentarze Reddit z pliku `kaggle.csv`) po kolumnie `score`.

## Zbiór danych

**WAŻNE:** Plik z danymi nie jest dołączony do repozytorium ze względu na rozmiar. Aby go uzyskać:

1. Pobierz plik `kaggle_RC_2019-05.zip` (udostępniony przez prowadzącego)
2. Rozpakuj archiwum - otrzymasz plik `kaggle_RC_2019-05.csv`
3. Zmień nazwę pliku na `kaggle.csv` lub zaktualizuj stałą `CSV_FILE` w kodzie

Plik zawiera ~1.9 miliona komentarzy z Reddita z następującymi kolumnami:
- `subreddit` - nazwa subreddita
- `body` - treść komentarza
- `controversiality` - kontrowersyjność (0 lub 1)
- `score` - wynik (liczba głosów) - **po tej kolumnie sortujemy**

## Algorytmy do zaimplementowania

| Plik | Algorytm | Złożoność czasowa | Złożoność pamięciowa |
|------|----------|-------------------|----------------------|
| `bubble_sort.py` | Bubble Sort (sortowanie bąbelkowe) | O(n²) | O(1) |
| `insertion_sort.py` | Insertion Sort (sortowanie przez wstawianie) | O(n²) | O(1) |
| `selection_sort.py` | Selection Sort (sortowanie przez wybieranie) | O(n²) | O(1) |
| `merge_sort.py` | Merge Sort (sortowanie przez scalanie) | O(n log n) | O(n) |
| `heap_sort.py` | Heap Sort (sortowanie przez kopcowanie) | O(n log n) | O(1) |
| `quick_sort.py` | Quick Sort (sortowanie szybkie) | O(n log n)* | O(log n) |

*Quick Sort ma złożoność O(n²) w najgorszym przypadku, ale O(n log n) średnio.

## Jak pracować z zadaniami

1. Otwórz plik z algorytmem (np. `bubble_sort.py`)
2. Znajdź funkcję sortującą oznaczoną komentarzem `# TODO: Zaimplementuj algorytm`
3. Zaimplementuj algorytm zgodnie z opisem w docstringu
4. Uruchom plik, aby przetestować swoją implementację

## Uruchomienie

```bash
# Uruchomienie pojedynczego algorytmu
python bubble_sort.py

# Porównanie wszystkich algorytmów (po zaimplementowaniu)
python benchmark_all.py
```

## Metryki wydajności

Każdy plik mierzy i wyświetla:
- **Czas wykonania** - w sekundach
- **Liczba porównań** - ile razy porównywaliśmy elementy
- **Liczba zamian/przesunięć** - ile razy przenosiliśmy elementy
- **Zużycie pamięci** - w MB
- **Poprawność** - czy tablica jest rzeczywiście posortowana

## Wskazówki

### Bubble Sort
- Porównuj sąsiednie elementy i zamieniaj je jeśli są w złej kolejności
- Powtarzaj aż lista będzie posortowana
- Optymalizacja: jeśli w danym przebiegu nie było żadnej zamiany, lista jest posortowana

### Insertion Sort
- Bierz elementy jeden po drugim
- Wstawiaj każdy element na właściwe miejsce w już posortowanej części

### Selection Sort
- Znajdź minimum w nieposortowanej części
- Zamień je z pierwszym elementem nieposortowanej części

### Merge Sort
- Podziel tablicę na dwie połowy
- Rekurencyjnie posortuj każdą połowę
- Scal posortowane połowy

### Heap Sort (dla chętnych)
- Zbuduj kopiec maksymalny (max-heap)
- Wielokrotnie usuwaj maksimum i odtwarzaj kopiec

### Quick Sort (dla chętnych)
- Wybierz pivot (element osiowy)
- Podziel tablicę na elementy mniejsze i większe od pivota
- Rekurencyjnie posortuj obie części

## Oczekiwane wyniki

Po poprawnej implementacji powinieneś zobaczyć:
- Posortowane wyniki od najmniejszego do największego `score`
- Komunikat "Poprawnie posortowano: True"

## Porównanie algorytmów

Po zaimplementowaniu wszystkich algorytmów uruchom `benchmark_all.py`, aby zobaczyć porównanie wydajności. Zauważ różnicę między algorytmami O(n²) a O(n log n) na dużych zbiorach danych!
