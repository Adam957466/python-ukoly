def vetsi_nez(seznam, prah):
    i = 0
    while seznam[i]<= prah:
        i += 1
        if i == len(seznam):
            return None
    return seznam[i]
cisla = [4, 7, 2, 7, 9, 7, 1]
prah_cisla = int(input("Zadej cislo: "))
prah = vetsi_nez(cisla, prah_cisla)
print(prah)