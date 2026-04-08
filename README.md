# Funkcje trygonometryczne

Dwa skrypty Pythona do analizy i wizualizacji równań trygonometrycznych:

- **`oblicz.py`** — rozwiązuje równanie trygonometryczne symbolicznie i numerycznie, rysuje wykres z zaznaczonymi rozwiązaniami.
- **`main.py`** — interaktywna aplikacja graficzna z suwakami, w której można na żywo modyfikować parametry funkcji i obserwować zmiany na wykresie.

---

## Przygotowanie środowiska (Windows 11)

### Krok 1 — Zainstaluj `uv`

`uv` to menedżer narzędzi Python. Zajmie się za Ciebie pobraniem odpowiedniej wersji Pythona oraz instalacją wszystkich wymaganych bibliotek.

1. Naciśnij klawisz **Windows**, wpisz **PowerShell**, a następnie kliknij prawym przyciskiem myszy i wybierz **„Uruchom jako administrator"**.
2. Wklej poniższe polecenie i naciśnij **Enter**:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

3. Poczekaj na zakończenie instalacji. Na końcu pojawi się komunikat o powodzeniu.
4. **Zamknij okno PowerShell i otwórz je ponownie** (ważne — bez tego nowe polecenie `uv` nie będzie widoczne).

### Krok 2 — Zainstaluj Git i Git Bash

Git to narzędzie do pobierania projektów z internetu. Git Bash to terminal dostarczany razem z Gitem, który ułatwia pracę z projektami.

1. Wejdź na stronę [https://git-scm.com/download/win](https://git-scm.com/download/win) — pobieranie powinno się rozpocząć automatycznie.
2. Uruchom pobrany instalator (plik `.exe`).
3. W trakcie instalacji możesz klikać **„Next"** pozostawiając domyślne opcje — są odpowiednie dla większości użytkowników.
4. Po zakończeniu instalacji w menu Start pojawi się aplikacja **Git Bash**.

### Krok 3 — Pobierz projekt

Otwórz **Git Bash** (wyszukaj go w menu Start) i wpisz:

```bash
git clone https://github.com/TWOJA-NAZWA/funkcje-trygonometryczne.git
cd funkcje-trygonometryczne
```

Jeśli nie chcesz instalować Gita, możesz pobrać projekt ręcznie: kliknij przycisk **„Code" → „Download ZIP"** na stronie repozytorium, rozpakuj archiwum, a następnie w PowerShell przejdź do folderu z projektem:

```powershell
cd C:\Users\TwojeImie\Downloads\funkcje-trygonometryczne
```

> Zastąp ścieżkę rzeczywistą lokalizacją folderu na Twoim komputerze.

### Krok 3 — Zainstaluj Python i wymagane biblioteki

Będąc w folderze projektu, wykonaj:

```powershell
uv sync
```

`uv` automatycznie pobierze wymaganą wersję Pythona (3.14) oraz zainstaluje wszystkie potrzebne biblioteki. Może to chwilę zająć przy pierwszym uruchomieniu.

---

## Uruchamianie skryptów

### `oblicz.py` — rozwiązywanie równania

```powershell
uv run oblicz.py
```

Skrypt wypisze rozwiązania w oknie terminala, a następnie otworzy okno z wykresem. Zamknij okno wykresu, aby zakończyć działanie skryptu.

### `main.py` — interaktywna aplikacja graficzna

```powershell
uv run main.py
```

Otworzy się okno aplikacji. Możesz:
- wpisać własne równanie w polu tekstowym (np. `sin(2*x) - cos(x)`),
- wybrać funkcję z listy rozwijanej,
- przesuwać suwaki A, B, C, aby zmieniać parametry funkcji.

Wykres aktualizuje się na bieżąco. Aby zakończyć pracę, zamknij okno aplikacji.

---

## Rozwiązywanie problemów

| Problem                                   | Rozwiązanie                                                  |
| ----------------------------------------- | ------------------------------------------------------------ |
| `uv : The term 'uv' is not recognized...` | Zamknij i ponownie otwórz PowerShell po instalacji `uv`.     |
| Ekran błędu przy `uv sync`                | Upewnij się, że jesteś w folderze projektu (polecenie `cd`). |
| Okno wykresu się nie otwiera              | Sprawdź, czy `uv sync` zakończył się bez błędów.             |
