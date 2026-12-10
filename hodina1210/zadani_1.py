# PŘÍKLAD ŘEŠENÍ ÚLOHY 1
def spocitej_vyskyty(seznam, hledane_cislo):
    i = 0
    pocet = 0
    while i < len(seznam):
        if seznam[i] == hledane_cislo:
            pocet += 1
        i += 1
    return pocet

# Vzorové vstupní hodnoty a příklad použití
cisla = [4, 7, 2, 7, 9, 7, 1]
hledane = 7

vysledek = spocitej_vyskyty(cisla, hledane)
print(f"Číslo {hledane} se v seznamu {cisla} vyskytuje {vysledek}x.")
# Výstup: Číslo 7 se v seznamu [4, 7, 2, 7, 9, 7, 1] vyskytuje 3x.

# Další příklady volání:
print(spocitej_vyskyty([10, 20, 30], 5))   # 0 (číslo se v seznamu nenachází)
print(spocitej_vyskyty([], 1))             # 0 (prázdný seznam)