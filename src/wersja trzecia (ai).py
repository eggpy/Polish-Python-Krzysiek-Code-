from openrouter import OpenRouter
import os
import sys

with open(sys.argv[1], "r", encoding="utf-8") as f:
    kod = f.read()

system_prompt = """Jesteś kompilatorem języka ppy (Pythona pisanego po polsku) do standardowego Pythona.

Zasady:
1. Przetłumacz otrzymany kod z języka ppy na poprawny kod w języku Python (np. wydrukować("hej") -> print("hej")).
2. Zwróć uwagę na polskie znaki i pisownię słów kluczowych/funkcji (np. "wydrukowac" zamiast "wydrukować").
3. Jeśli wykryjesz błąd ortograficzny, literówkę lub brak polskiego znaku w składni ppy, Twoją jedyną odpowiedzią ma być dokładnie ten ciąg znaków:
ERR: wykryto błąd gramatyczny
4. Jeśli nie ma błędów, zwróć WYŁĄCZNIE czysty kod Pythona gotowy do uruchomienia.
5. Nie używaj bloków markdown (żadnych ```python ani ```), żadnych wyjaśnień, komentarzy ani dodatkowego tekstu przed lub po kodzie."""

with OpenRouter(
    api_key=os.getenv("OPENROUTER_API_KEY", "sk-or-YOUR_OPENROUTER_API_KEY"),
) as open_router:
    res = open_router.chat.send(
        model="openrouter/free",
        messages=[
            {"role": "system", "content": system_prompt},
            {"content": kod, "role": "user"},
        ],
        stream=False
    )

    if res.choices[0].message.content.startswith("ERR"):
        print(res.choices[0].message.content)
    else:
        exec(res.choices[0].message.content)
    