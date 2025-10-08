"""
4️⃣ Szó cseréje másikra – ételrendelés módosítása
Feladat: A rendelésben az „alma” helyett cseréld „körtére”, ha a boltban nincs alma.
"""

order = str(input ("Mit szeretnél rendelni? \n"))

repc = order.replace("alma", "körte")
van = order.count ("alma")

if van > 0:
    print (f"Nincsen alma, rendelj mást inkább: {repc}")

else:
    print ("Rendelés leadva!")

"""
if order.find("alma") != 1:
    print (f"Elfogyott az alma rendelj inkább: {repc}")
"""