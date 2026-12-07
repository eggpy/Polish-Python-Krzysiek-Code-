import sys

nazwa = sys.argv[1]

with open(nazwa, "r", encoding="utf-8") as f:
    plik = f.read()


wykonanie = plik.replace("wydrukować", "print")
wykonanie = wykonanie.replace("wejście", "input")
wykonanie = wykonanie.replace("w_przeciwnym_razie_jeśli", "elif")
wykonanie = wykonanie.replace("w_przeciwnym_razie", "else")
wykonanie = wykonanie.replace("jeśli", "if")
wykonanie = wykonanie.replace("Prawda", "True")
wykonanie = wykonanie.replace("w", "in")
wykonanie = wykonanie.replace("dopóki", "while")
wykonanie = wykonanie.replace("do", "for")
wykonanie = wykonanie.replace("zakres", "range")
wykonanie = wykonanie.replace("Fałsz", "False")

exec(wykonanie)
