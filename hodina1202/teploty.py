def nacti_teploty(pocet_dni=7):
    teploty = []
    dny = ("pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle")
    for i in range(pocet_dni):
        popis = dny[i] if i < len(dny) else f"{i + 1}. den"     # pocet dnu
        hodnota = float(input(f"Zadej teplotu ({popis}): "))
        teploty.append(hodnota)
    return teploty


def prumerna_teplota(teploty):      #pruměrná teplota
    return sum(teploty) / len(teploty)


def nejnizsi_teplota(teploty):      #nejnizsi teplota
    return min(teploty)

def nejvyssi_teplota(teploty):      #nejvyzsi teplota      
    return max(teploty)


def analyzuj_odchylky(teploty, prumer):     #pocet teplot a dnu nad nebo pod prumerem
    pod_teploty = []
    nad_teploty = []
    pod_dny = []
    nad_dny = []

    for poradi, t in enumerate(teploty, start=1):       #nepoviné rozsreni
        if t < prumer:
            pod_teploty.append(t)       #append dává teploty a dny na konec proměnné
            pod_dny.append(poradi)
        elif t > prumer:
            nad_teploty.append(t)
            nad_dny.append(poradi)

    return pod_teploty, nad_teploty, pod_dny, nad_dny


def vypis_vysledky(teploty):        # přprava na výpisy
    prumer = prumerna_teplota(teploty)
    nejmensi = nejnizsi_teplota(teploty)
    nejvyssi = nejvyssi_teplota(teploty)
    pod_teploty, nad_teploty, pod_dny, nad_dny = analyzuj_odchylky(teploty, prumer)

    print("\n--- Výsledky měření ---")      #\n na začátku udělá prázdný řádek
    print(f"Průměrná týdenní teplota: {prumer:.2f} °C")     #prumerna teplota - :.2f zaokrouhli na dve desitiny cisla
    print(f"Nejnižší naměřená teplota: {nejmensi} °C")      # nejnizsiteplota
    print(f"Nejnižší naměřená teplota: {nejmensi} °C")      # nejvyssi
    print(f"Nejvyšší naměřená teplota: {nejvyssi} °C")      
    print(f"Počet nadprůměrných dnů: {len(nad_teploty)}")       #pocet podprumernych teplot
    print(f"Počet podprůměrných dnů: {len(pod_teploty)}")       #pocet nadprumernych teplot

    print("\n--- Rozšíření ---")
    print("Podprůměrné teploty:", pod_teploty)      #seznam podprumernych teplot
    print("Nadprůměrné teploty:", nad_teploty)      #seznam nadprumernych teplot
    print("Pořadí podprůměrných dnů:", [f"{d}." for d in pod_dny])      #poradí podprumernych dnu - for d in pod_dny prochází každé číslo dne "d" v seznamu pod_dny(zkrácený řetězec for)
    print("Pořadí nadprůměrných dnů:", [f"{d}." for d in nad_dny])      #poradí nadprumernych dnu


# Hlavní část programu
namerene_teploty = nacti_teploty(7)     # 7 se zeptá na teplotu a hodnotu uloží do namerene_teploty
vypis_vysledky(namerene_teploty)        #spočítá všechny statistiky a vypíše je