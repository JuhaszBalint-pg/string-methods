"""
1️⃣ Kis- és nagybetűssé alakítás – névformázás
Feladat: Kérj be egy felhasználónevet a regisztrációhoz, majd jelenítsd meg háromféleképpen:
nagybetűs (pl. címkén vagy azonosítóban),


kisbetűs (pl. email összehasonlításhoz),


csak az első betű nagy (személyes üdvözlésnél).
"""

uname = str(input ("Adj meg egy felhasználó nevet! \n"))
upcasew = uname.capitalize()

print (f"Nagy kezdőbetűs szó {upcasew}")
lowcasew = uname.lower()

print (f"Kis kezdőbetűs szó {lowcasew}")

"""
alllowcasew = uname.islower()
print (f"Csupa kisbetűs szó {alllowcasew}")
"""

allupcasew = uname.upper()
print (f"Csupa nagybetűs szó {allupcasew}")

swapcase = uname.swapcase()
