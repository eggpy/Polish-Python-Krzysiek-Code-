Polski pseudo język programowania kompilowany do pythona. Zamienia poszczególne polskie słowa na ich odpowiedniki.

## Instalacja
aby zainstalować biblioteki potrzebne w nowej wersji trzeciej polskiego Pythona w terminalu wpisz:

```cmd
pip install openrouter
```

## Używanie

stwórz plik z rozszerzeniem .ppy np. `plik.ppy` i zapisz w nim kod programu używając poleceń z listy poniżej. Chyba że używasz nowej wersji w której ai translatuje kod. można wtedy pisać wszystkie komendy nawet te których nie ma na tej liście.
Żeby wygenerować kod pythona użyj

```cmd
python src/main.py plik.ppy
```

albo używając nowej wersji która translatuje kod używając ai z openrouter

```cmd
python "src/wersja trzecia (ai).py" plik.ppy
```

nie zapomnij w pliku *werjsa trzecia (ai)* podmienić  tej linii
```python
api_key=os.getenv("OPENROUTER_API_KEY", "sk-or-YOUR_OPENROUTER_API_KEY"),
```
na taką która zawiera twój klucz api.

polecenie to wygeneruje plik `.py` który potem możesz uruchomić

## Lista poleceń

| Polski                     | Python                  |
| -------------------------- | ----------------------- |
| `wydrukować`               | `print`                 |
| `wejście`                  | `input`                 |
| `zaimportuj`               | `import`                |
| `jeśli`                    | `if`                    |
| `w_przeciwnym_razie_jeśli` | `elif`                  |
| `w_przeciwnym_razie`       | `else`                  |
| `dopóki`                   | `while`                 |
| `do ... w ... zakres(...)` | `for ... in range(...)` |

## Uwagi

- Linie starting with `#` są ignorowane (komentarze).
- Słowo `Prawda` w połączeniu z `dopóki` tłumaczone jest na `True`.
