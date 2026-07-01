def ggt(m, n):

    """

    Berechnet den größten gemeinsamen Teiler (ggt) von m und n

    mithilfe des euklidischen Algorithmus.

    """

    while n != 0:

        r = m % n

        m = n

        n = r

    return m
 
# Benutzereingabe:

zahl1 = int(input("Gib die erste Zahl ein: "))

zahl2 = int(input("Gib die zweite Zahl ein: "))
 
ergebnis = ggt(zahl1, zahl2)

print(f"Der ggt von {zahl1} und {zahl2} ist {ergebnis}")

 
