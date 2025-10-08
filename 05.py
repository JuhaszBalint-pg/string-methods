"""
5️⃣ Szó elejének/végének ellenőrzése – email ellenőrzés
Feladat: Kérj be egy email címet a regisztrációhoz, majd ellenőrizd, hogy Gmail-es-e.
"""

email = str(input ("Add meg az emailcímedet! \n"))

if email.endswith("@gmail.com") == 1:
    print ("Googles email címed van!")

else:
    print ("Nem googles email címed van!")