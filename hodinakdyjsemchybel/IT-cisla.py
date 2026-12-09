def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    else:
        return ""


def preved_soustavu(cislo, zaklad):
    # Kontrola neplatneho cisla
    if cislo < 0:
        return None

    # Kontrola podporovanych IT zakladu (2, 8, 10, 16)
    platny_zaklad = (zaklad == 2) or (zaklad == 8) or (zaklad == 10) or (zaklad == 16)
    if not platny_zaklad:
        return None

    # pripad pro nulu
    if cislo == 0:
        return "0"

    vysledek = ""
    aktualni_cislo = cislo

    while aktualni_cislo > 0:
        zbytek = aktualni_cislo % zaklad
        znak = cifra_na_znak(zbytek)
        vysledek = znak + vysledek
        aktualni_cislo = aktualni_cislo // zaklad

    return vysledek


# Hlavni cast programu: prevodni tabulka (0 az 20) 
print("DEC | BIN   | OCT | HEX")
print("------------------------")

x = 0
while x <= 20:
    bin_val = preved_soustavu(x, 2)
    oct_val = preved_soustavu(x, 8)
    hex_val = preved_soustavu(x, 16)

    radek = str(x) + "   | " + bin_val + " | " + oct_val + "  | " + hex_val
    print(radek)

    x += 1

print("Test neplatneho cisla:", preved_soustavu(-5, 2))     # Kontrola chyb
print("Test neplatneho zakladu:", preved_soustavu(10, 5))