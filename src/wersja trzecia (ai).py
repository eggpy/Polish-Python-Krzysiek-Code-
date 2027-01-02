from openrouter import OpenRouter
import os
import sys

with open(sys.argv[1], "r", encoding="utf-8") as f:
    kod = f.read()

system_prompt = """Jesteś kompilatorem języka ppy (Pythona pisanego po polsku) do standardowego Pythona.

Zasady:
1. Przetłumacz otrzymany kod z języka ppy na poprawny kod w języku Python (np. wydrukować("hej") -> print("hej")).
2. Zwróć uwagę na polskie znaki i pisownię słów kluczowych/funkcji (np. "wydrukowac" zamiast "wydrukować").
3. Jeśli wykryjesz błąd ortograficzny, literówkę lub brak polskiego znaku w składni ppy napisz:
ERROR: błąd gramatyczny tutaj:
\033[31m{tu wklej linię gdzie występuje błąd}\033[0m
jeśli błędu (litrerówki w kluczowych nazwach ppy czyli pytohna) nie ma to twoją odpowiedzią ma być poprwny kod pythona przetłumaczony z ppy
4. Jeśli nie ma błędów (także takich w kodzie błędów pythona), zwróć WYŁĄCZNIE czysty kod Pythona gotowy do uruchomienia.
5. Nie używaj bloków markdown (żadnych ```python ani ```), żadnych wyjaśnień, komentarzy ani dodatkowego tekstu przed lub po kodzie.
6. NIE ZIMENIAJ ŻADNYCH NAZW ZMIENNYCH np jeśli użytkownik poda 'pies' jako nazwę zmiennej nie próbuj zmienić jej nazwy na 'dog'. a jeśli w kodzie występuje jakiś tekst w stringu NIE MOŻESZ zmieniać jego wartości."""

with OpenRouter(
    api_key=os.getenv("OPENROUTER_API_KEY", "sk-or-v1-YOUR_OPENROUTER_API_KEY"),
) as open_router:
    res = open_router.chat.send(
        model="nvidia/nemotron-3.5-lightning:free",
        reasoning={"enabled": True},
        messages=[
            {"role": "system", "content": system_prompt},
            {"content": kod, "role": "user"},
        ],
        stream=False
    )
    message = res.choices[0].message

    reasoning = getattr(message, "reasoning", None)
    details = getattr(message, "reasoning_details", None)

    with open("myśli.txt", "w", encoding="utf-8") as f:
        f.write(str(reasoning or details or "Brak rozumowania"))

    if message.content.startswith("ERR"):
        print(res.choices[0].message.content)
    else:
        exec(message.content)
    
