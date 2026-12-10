
def nasob_seznam (seznam):
    i = 0
    cisla = []
    while i < len(seznam):
        cisla.append(seznam[i]*2)
        i += 1
    return cisla

seznam_cisla = [4, 7, 2, 7, 9, 7, 1]

vysledek = nasob_seznam(seznam_cisla)

print(vysledek)