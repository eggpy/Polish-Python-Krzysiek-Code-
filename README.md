Polski pseudo język programowania kompilowany do pythona. Zamienia poszczególne polskie słowa na ich odpowiedniki.

## Instalacja

```cmd
pip install .
```

## Używanie

stwórz plik z rozszerzeniem .ppy np. `plik.ppy` i zapisz w nim kod programu używając poleceń z listy poniżej. Żeby wygenerować kod pythona użyj

```cmd
poe generuj plik.ppy
```

polecenie to wygeneruj plik `.py` który potem możesz uruchomić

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

- Linie startujące z `#` są ignorowane ponieważ sa komentarzami
- Słowo `Prawda` w połączeniu z `dopóki` tłumaczone jest na `True`.
