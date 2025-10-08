"""
3️⃣ Szó keresése a szövegben – tartalom ellenőrzés
Feladat: Kérj be egy bejegyzést a közösségi oldalra, majd ellenőrizd, hogy szerepel-e benne a „Python” szó.
"""

search_txt = str(input ("Add meg mit akarsz az oldaladra bejegyezni!: \n "))
pytcon = search_txt.count("python")

print (f"A szövegedben a python szó {pytcon}-szer szerepel")

if pytcon == 1:
    print ("A szövegedben a python szó 1x szerepel")

elif pytcon > 1:
    print ("A szövegedben többször szerepel a python szó")

else:
    print ("A szövegedben nem szerepel a python szó") 