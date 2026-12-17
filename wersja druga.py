import sys

nazwa = sys.argv[1]
e = ""

with open(nazwa, "r", encoding="utf-8") as f:
    plik = f.read()
    linie = plik.splitlines()

for i in range(len(linie)):
    linia = linie[i]
    if linia.startswith("#"):
        continue
    
    if "wydrukować" in linia:
        e += linia.replace("wydrukować", "print") + "\n" 
    if "wejście" in linia:
        e += linia.replace("wejście", "input") + "\n"
    if "zaimportuj" in linia:
        e += linia.replace("zaimportuj", "import") + "\n"
    if "inaczej_jeśli" in linia:
        e += linia.replace("inaczej_jeśli", "elif") + "\n"
    elif "inaczej" in linia:
        e += linia.replace("inaczej", "else") + "\n"
    elif "jeśli" in linia:
        e += linia.replace("jeśli", "if") + "\n"
    if "dopóki" in linia:
        translated_while = linia
        translated_while = translated_while.replace("dopóki", "while")
        if "Prawda" in translated_while:
            translated_while = translated_while.replace("Prawda", "True")
        e += translated_while + "\n"
        continue
    if "do" in linia:
        translated_for = linia
        translated_for = translated_for.replace("do", "for") 
        if "w" in linia:
            translated_for = translated_for.replace("w", "in") 
        if "zakres" in linia:
            translated_for = translated_for.replace("zakres", "range") 
        e += translated_for + "\n"
    

print(e)
exec(e)
    
