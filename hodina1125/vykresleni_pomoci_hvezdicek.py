def vygeneruj_ctverec(strana_a):    # funkce pro ctverec
    a = 0    
    while (a < strana_a):
        print("*" * strana_a)
        a += 1

def vygeneruj_obdelnik( strana_a, strana_b ):   # funkce pro obdelnik
    a = 0
    while a < strana_b:
        print("*" * strana_a)
        a += 1

def vygeneruj_prazdny_ctverec(strana_a):    # funkce pro prazdny ctverec
    if strana_a <= 0:
        return None
    i = 0
    while i < strana_a:
        if i == 0 or i == strana_a - 1 or strana_a == 1:
            print("*" * strana_a)
        else:
            print("*" + " " * (strana_a - 2) + "*")
        i += 1

def vygeneruj_prazdny_obdelnik(strana_a, strana_b): # funkce pro prazdny obdelnik
    if strana_a <= 0 or strana_b <= 0:
        return None
    i = 0
    while i < strana_b:
        if i == 0 or i == strana_b - 1:
            print("*" * strana_a)
        elif strana_a == 1:
            print("*")
        else:
            print("*" + " " * (strana_a - 2) + "*")
        i += 1

def vygeneruj_levy_trojuhelnik(strana_a):   # funkce pro levy trojuhelnik
    i = 1
    while i <= strana_a:
        print("*" * i)
        i += 1

def vygeneruj_pravy_trojuhelnik(strana_a):  # funkce pro pravy trojuhelnik
    i = 1
    while i <= strana_a:
        mezery = " " * (strana_a - i)
        hvezdicky = "*" * i
        print(mezery + hvezdicky)
        i += 1

def vygeneruj_rovnoramenny_trojuhelnik(strana_a):   # funkce pro rovnomerny trojuhelnik
  if strana_a % 2 != 0:
    k = 1
  else:
    k = 2

  while k <= strana_a:
    
    mezery = " " * ((strana_a - k) // 2)
    print(mezery + "*" * k)
    k += 2

print("******************************************")

print("Vítej v programu na vytváření tvarů")

print("******************************************")

pokracovat = "ano"
while pokracovat == "ano":
    druh = input("Jaký obrazec chceš vykreslit? ")
    if druh in ("c", "cn", "tpl", "tpp", "tr"):
        velikost = int(input("Jak velká má být jeho strana / výška? "))
        vysledek = None
        if druh == "c":
            vysledek = vygeneruj_ctverec(velikost)
        elif druh == "cn":
            vysledek = vygeneruj_prazdny_ctverec(velikost)
        elif druh == "tpl":
            vysledek = vygeneruj_levy_trojuhelnik(velikost)             #podminky pro vykresleni tvarů
        elif druh == "tpp":
            vysledek = vygeneruj_pravy_trojuhelnik(velikost)
        elif druh == "tr":
            vysledek = vygeneruj_rovnoramenny_trojuhelnik(velikost)

        if vysledek is None and velikost <= 0:
            print("Chyba: Neplatná hodnota.")

    elif druh in ("o", "on"):
        sirka = int(input("Zadej šířku obdélníku: "))           #podminka pro vykreslení obdelníku (musí být mimo protože zadáváme víc stran)
        vyska = int(input("Zadej výšku obdélníku: "))
        vysledek = None

        if druh == "o":
            vysledek = vygeneruj_obdelnik(sirka, vyska)
        elif druh == "on":
            vysledek = vygeneruj_prazdny_obdelnik(sirka, vyska)

        if vysledek is None and (sirka <= 0 or vyska <= 0):
            print("Chyba: Neplatná hodnota.")

    else:
        print("Neznámý tvar.")

    pokracovat = input("Chceš vykreslit další obrazec? ")       #ukol k zvopakovani cyklu

print("DĚKUJI ZA POUŽITÍ PROGRAMU")
