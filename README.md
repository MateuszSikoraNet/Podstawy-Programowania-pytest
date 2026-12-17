# Podstawy Programowania - pisanie testów w pytest

Ćwiczenia dotyczące pisania testów jednostkowych w [pytest](https://docs.pytest.org/) i mierzenia pokrycia kodu testami
([pytest-cov](https://pytest-cov.readthedocs.io/)) z przedmiotu Podstawy Programowania.

## Jak utworzyć własne repozytorium z tego szablonu

Zanim rozpoczniesz rozwiązywanie zadań, musisz utworzyć własną kopię tego projektu na swoim koncie GitHub. Projekt ten jest przygotowany jako **szablon (template)**. Aby to zrobić, postępuj zgodnie z poniższymi krokami:

1. Upewnij się, że jesteś zalogowany na swoje konto GitHub.
2. Na stronie głównej tego repozytorium (nad listą plików, po prawej stronie) znajdź i kliknij zielony przycisk **"Use this template"**.
3. Z rozwijanego menu wybierz opcję **"Create a new repository"**.
4. W formularzu tworzenia nowego repozytorium:
   * **Owner:** Wybierz swoje konto studenta.
   * **Repository name:** Nazwij swoje repozytorium zgodnie z następującym szablonem `grupa-nralbumu-Nazwisko-Imie-pytest` (np. `INF-1-12-26-27Z-12345-Sikora-Mateusz-pytest`).
   * **Privacy:** Wybierz **Public** (publiczne).
5. Kliknij przycisk **"Create repository from template"** na dole strony.
6. GitHub wygeneruje dla Ciebie nowe repozytorium, zawierające wszystkie pliki z tego szablonu, ale z czystą historią commitów.
7. Otwórz terminal, sklonuj swoje **nowo utworzone** repozytorium na dysk (`git clone <link-do-twojego-repo>`) i przejdź do instrukcji poniżej.

## Jaki jest cel

W pliku `src/quadratic_function.py` jest gotowa klasa `QuadraticFunction`, która opisuje funkcję kwadratową
`f(x) = ax² + bx + c`. Potrafi policzyć wartość funkcji, wyróżnik (deltę), miejsca zerowe i wierzchołek paraboli.
**Tego kodu nie zmieniasz.**

Twoim zadaniem jest napisać do niej **testy** w pliku `tests/test_quadratic_function.py`. Plik zawiera już klasę
`TestQuadraticFunction` z **pustymi metodami testowymi** (`pass`). Nad każdym `pass` jest komentarz, który
słownie opisuje, **co** należy w tej metodzie sprawdzić. Ty zamieniasz `pass` na prawdziwy kod testu.

Zadanie jest zaliczone, gdy:

* wszystkie testy przechodzą,
* testy pokrywają **100%** kodu w katalogu `src` (każdą linię i każdą gałąź `if`).

Każdy wynik poniżej 100% kończy się **czerwonym CI**.

Metoda pracy (w stylu TDD - Test Driven Development):

1. Wybierasz jedną pustą metodę testową i czytasz komentarz.
2. **Najpierw na kartce** liczysz, jaki wynik powinien wyjść (np. jakie są miejsca zerowe `x² - 3x + 2`).
3. Piszesz test z tym oczekiwanym wynikiem i uruchamiasz testy.
4. Sprawdzasz w raporcie pokrycia, które linie są już przetestowane, a których jeszcze brakuje.
5. Powtarzasz, aż pokrycie wyniesie 100%.

Potrzebujesz **aktualnej wersji uv**. Pythona 3.12, 3.13 lub 3.14 uv znajdzie na komputerze,
a jeśli go nie ma, **sam go pobierze**. CI działa na wszystkich trzech wersjach.

## Struktura repozytorium

| Plik | Co zawiera |
|---|---|
| `src/quadratic_function.py` | klasa `QuadraticFunction` - kod, który testujesz (**nie zmieniaj go**) |
| `tests/test_quadratic_function.py` | klasa `TestQuadraticFunction` z pustymi metodami - **tu piszesz swoje rozwiązanie** |
| `pyproject.toml` | konfiguracja projektu, narzędzia `pytest` i `pytest-cov` w grupie `dev` oraz ustawienia pokrycia |
| `uv.lock` | dokładne wersje wszystkich pakietów |
| `.github/workflows/pytest.yml` | CI uruchamiające testy i sprawdzające pokrycie |

Ustawień w `pyproject.toml` **nie zmieniaj**. Najważniejsze z nich:

* `[tool.pytest.ini_options]` - `pythonpath = ["src"]` pozwala w testach napisać `from quadratic_function import QuadraticFunction`,
  a `addopts` sprawia, że **każde** uruchomienie `pytest` od razu mierzy pokrycie kodu z katalogu `src`.
* `[tool.coverage.run]` z `branch = true` - mierzone jest także **pokrycie gałęzi**. Nie wystarczy, że linia z `if`
  się wykonała: test musi sprawdzić przypadek, gdy warunek jest prawdziwy, **i** przypadek, gdy jest fałszywy.
* `[tool.coverage.report]` z `fail_under = 100` - przy pokryciu mniejszym niż 100% `pytest` kończy się błędem.

## Jak pisać testy w pytest

Test to zwykła metoda, której nazwa zaczyna się od `test_`. W środku tworzysz obiekt, wywołujesz metodę
i sprawdzasz wynik słowem kluczowym `assert`:

```python
def test_value(self):
    f = QuadraticFunction(1, 0, 0)    # f(x) = x^2
    assert f.value(3) == 9
```

Przydatne konstrukcje:

| Zapis | Do czego służy |
|---|---|
| `assert wynik == oczekiwany` | sprawdza, czy wynik jest równy oczekiwanemu |
| `assert wynik is True` | sprawdza, czy wynik to dokładnie `True` (podobnie `is False`) |
| `assert wynik == pytest.approx(0.01)` | porównuje liczby zmiennoprzecinkowe z małą tolerancją (`0.1 * 0.1` to nie jest dokładnie `0.01`) |
| `with pytest.raises(ValueError):` | sprawdza, czy kod wewnątrz bloku **rzuca** wyjątek `ValueError` |

Na co uważać:

* **Pusta metoda z `pass` też jest „zielona”.** Test, który niczego nie sprawdza, zawsze przechodzi. Dlatego
  na początku wszystkie testy są zielone, a mimo to CI jest czerwone - pokrycie jest daleko od 100%.
* **Oczekiwany wynik licz sam**, a nie kopiuj wzoru z kodu. Test, który powtarza wzór z `src`, powtórzy też jego błąd.
* **Krotka z jednym elementem** to `(1.0,)` - z przecinkiem. Samo `(1.0)` to zwykła liczba.
* **100% pokrycia to nie dowód, że kod jest dobry.** Oznacza tylko, że każda linia się wykonała. Dlatego
  w części metod sprawdzasz kilka przypadków, chociaż do pokrycia wystarczyłby jeden.

Dokumentacja:

* https://docs.pytest.org/en/stable/getting-started.html
* https://docs.pytest.org/en/stable/how-to/assert.html
* https://pytest-cov.readthedocs.io/en/latest/
* https://coverage.readthedocs.io/en/latest/branch.html

## Przygotowanie środowiska

Wszystkie komendy uruchamiaj **z głównego katalogu repozytorium**.

Zainstaluj uv (jednorazowo, globalnie dla użytkownika) zgodnie z instrukcją w dokumentacji:
https://docs.astral.sh/uv/getting-started/installation/

Sprawdź instalację:

```bash
uv --version                     # powinno pokazać uv 0.x.y
```

**Nie tworzysz** ręcznie `venv`. uv samo zakłada wirtualne środowisko projektu w katalogu `.venv`
i instaluje do niego `pytest` oraz `pytest-cov` (grupa `dev` instaluje się domyślnie):

```bash
uv sync
```

Polecenia uruchamiasz w tym środowisku przez `uv run ...` (np. `uv run pytest`).
Środowisko leży w katalogu `.venv` (przydaje się do wskazania interpretera w IDE). Nie commitujesz go -
jest w `.gitignore`.

## Jak uruchomić testy

### Wszystkie testy naraz (z pomiarem pokrycia)

```bash
uv run pytest -v
```

### Pojedynczy test

```bash
uv run pytest -v tests/test_quadratic_function.py::TestQuadraticFunction::test_value
```

### Testy pasujące do nazwy

```bash
uv run pytest -v -k roots
```

Flaga `-v` (verbose) wypisuje nazwy testów. Bez niej zobaczysz tylko kropki.

## Jak czytać raport pokrycia

Po testach `pytest-cov` wypisuje tabelę. Na początku pracy wygląda mniej więcej tak:

```
Name                        Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------------
src/quadratic_function.py      28     20      6      0    24%   9-13, 17, 21, 26-34, 38-40, 44
-----------------------------------------------------------------------
TOTAL                          28     20      6      0    24%
FAIL Required test coverage of 100.0% not reached. Total coverage: 23.53%
```

| Kolumna | Znaczenie |
|---|---|
| `Stmts` | liczba instrukcji w pliku |
| `Miss` | instrukcje, których żaden test nie wykonał |
| `Branch` | liczba gałęzi (każdy `if` ma dwie: warunek prawdziwy i fałszywy) |
| `BrPart` | gałęzie sprawdzone tylko częściowo (np. `if` był tylko prawdziwy) |
| `Cover` | procent pokrycia |
| `Missing` | **numery linii**, których brakuje (zapis `26->28` oznacza nieprzetestowaną gałąź z linii 26 do 28) |

Kolumna `Missing` podpowiada, który test napisać jako następny: otwórz `src/quadratic_function.py`
i zobacz, co jest w tych liniach.

Jeśli wolisz podgląd w przeglądarce, wygeneruj raport HTML i otwórz plik `htmlcov/index.html`
(niepokryte linie są zaznaczone na czerwono):

```bash
uv run pytest --cov-report=html
```

Na końcu pracy raport ma wyglądać tak:

```
TOTAL                          28      0      6      0   100%
Required test coverage of 100.0% reached. Total coverage: 100.00%
```

## Tryb pracy krok po kroku

1. Zainstaluj środowisko: `uv sync`.
2. Uruchom testy: `uv run pytest -v`. Wszystkie testy będą zielone (są puste), ale pokrycie wyniesie
   około 24% i pytest zgłosi błąd. To normalne.
3. Wybierz pustą metodę (np. `test_init_stores_coefficients`), przeczytaj komentarz i zamień `pass` na test.
4. Uruchom testy i sprawdź, czy test przechodzi i czy pokrycie wzrosło.
5. Gdy test jest zielony, zrzuć pracę do Gita i wyślij na GitHub
   (np. `git add tests/test_quadratic_function.py && git commit -m "Test konstruktora" && git push`).
   Rób tak po **każdym** napisanym teście.
   Lepiej wiele małych commitów niż jeden duży.
6. Powtarzaj dla kolejnych metod, aż wszystkie będą wypełnione.
7. Na koniec puść całość (`uv run pytest -v`) i upewnij się, że pokrycie wynosi **100%**.

## CI

Każdy push odpala automatycznie workflow GitHub Actions
(`.github/workflows/pytest.yml`) osobno dla Pythona 3.12, 3.13 i 3.14. Workflow:

1. instaluje uv i wybraną wersję Pythona,
2. instaluje pakiety dokładnie w wersjach z `uv.lock` (`uv sync --locked`),
3. uruchamia `pytest` z pomiarem pokrycia linii i gałęzi oraz flagą `--cov-fail-under=100`.

Jeśli którykolwiek test nie przechodzi **albo** pokrycie jest mniejsze niż 100%, CI jest czerwone.

Czerwone CI w trakcie pracy to normalny etap TDD, a nie błąd. Zadanie jest skończone,
gdy **CI jest zielone na wszystkich trzech wersjach Pythona**.
