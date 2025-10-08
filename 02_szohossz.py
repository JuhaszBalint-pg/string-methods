"""
2️⃣ Szóhossz meghatározása – tweet vagy SMS ellenőrzés
Feladat: Kérj be egy üzenetet a felhasználótól, majd írd ki, hány karakterből áll. Hasznos lehet például Twitter/SMS hosszkorlátozás ellenőrzéséhez.
"""

w = str(input ("Adj meg egy szót: \n"))

lcf = len(w)

print (f"A szavad hossza {lcf} karakter")

if lcf <= 5:
    print ("Nem túl hosszú a szavad!")

else:
    print ("A szöveged túl hosszú!")