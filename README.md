# python1-course

[Release](https://github.com/eo-agh/python1-2526-WojtekKozieja/actions/workflows/release.yml)

Kod z zajęć kursu **Python 1** na AGH.

## Struktura projektu
```
├── python1course/          # Główny pakiet
│   ├── zajecia04/          # Programowanie obiektowe
│   ├── zajecia05/          # Iteratory, generatory, context managery
│   ├── zajecia06/          # Dekoratory i wyjątki
│   └── zajecia07/          # Logs
│
├── tests/                  # Testy
│   ├── unit/
│   └── e2e/
│
├── main_zajecia04.py       # Skrypty demonstracyjne
├── main_zajecia05.py
└── main_zajecia06.py
```

### zajecia04 – Programowanie obiektowe

Implementacja systemu zarządzania flotą karetek pogotowia. Projekt obejmuje klasy
`Ambulance`, `Station`, `Employee` i `Driver` modelujące zasoby stacji, oraz klasy
`Incident`, `IncidentQueue` i `IncidentManager` do obsługi zgłoszeń. Manager
automatycznie przydziela najbliższą dostępną karetkę do incydentu.

### zajecia05 – Iteratory, generatory, context managery

Trzy niezależne implementacje:

- `FibonacciIterator` – iterator generujący kolejne liczby Fibonacciego, implementuje
  protokół iteratora (`__iter__`, `__next__`)
- `DniTygodnia` – generator zwracający kolejne dni tygodnia za pomocą `yield`
- `FileLock` – context manager do blokowania pliku przez plik `.lock`, obsługuje
  timeout jeśli plik jest już zajęty przez inny proces

### zajecia06 – Dekoratory i wyjątki

- `czas` – dekorator mierzący czas wykonania funkcji z możliwością wyboru jednostki
  (`seconds` lub `microseconds`)
- `Kino` – system rezerwacji miejsc w kinie z własną hierarchią wyjątków:
  `MultipleUserError`, `SitReservetedError`, `LackOfSit`, `CancelingError`

### zajecia07 – Logowanie

Moduł `utils/logging.py` dostarcza funkcję `get_logger()` tworzącą logger
z dwoma handlerami: konsolowym (poziom INFO) i plikowym (poziom DEBUG).
Logi plikowe zapisywane są w folderze `logs/` z datą w nazwie pliku.

## Skrypty demonstracyjne

W głównym folderze znajdują się skrypty pokazujące działanie kodu z każdych zajęć:

```bash
python main_zajecia04.py   # tworzy karetki, kolejkę zgłoszeń, symuluje podwyżkę kierowcy
python main_zajecia05.py   # uruchamia iterator Fibonacciego, generator dni tygodnia i FileLock
python main_zajecia06.py   # demonstruje rezerwację kina i pomiar czasu dekoratorem
```

## Uruchomienie

Projekt skonfigurowany jest pod **Dev Containers** – wymagany jest Docker i VS Code
z rozszerzeniem *Dev Containers*

Otwórz projekt w VS Code i wybierz **Reopen in Container**. Docker automatycznie
zbuduje środowisko na podstawie `Dockerfile`.

Po uruchomieniu kontenera zainstaluj pakiet i utwórz folder na logi:

```bash
pip install -e .
mkdir -p logs
```

Następnie możesz korzystać z komend:

```bash
make test      # uruchom testy
make lint      # sprawdź kod
make format    # sformatuj kod
```

## Releases

Nowe wersje tworzone są przez nadanie taga zgodnego z wersją w `pyproject.toml`:

```bash
git tag v0.1.0
git push origin v0.1.0
```

GitHub Actions automatycznie uruchomi testy, zbuduje paczkę i stworzy release.
