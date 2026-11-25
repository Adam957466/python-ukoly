
def vygeneruj_ctverec(strana_a):
    a = 0    
    while (a < strana_a):
        print("*" * strana_a)
        a += 1

def vygeneruj_obdelnik( strana_a, strana_b ):
    a = 0
    while a < strana_b:
        print("*" * strana_a)
        a += 1

def vygeneruj_prazdny_ctverec(strana_a):
    i = 0
    while i > strana_a:
        if i == 0 or i == strana_a - 1:
            print("*" * strana_a)
        else: 
            print("*" + " " * (strana_a - 2) + "*")
        i += 1

def vygeneruj_prazdny_obdelnik(strana_a, strana_b):
    i = 0
    while i < strana_b:
        if i == 0 or i == strana_b - 1:
            print("*" * strana_a)
        else:
            if strana_a == 1:
                print("*")
            else:
                print("*" + " " * (strana_a - 2) + "*")
                i += 1

def vygeneruj_levy_trojuhelnik(strana_a):
    i = 1
    while i <= strana_a:
        print("*" * i)
        i += 1

def vygeneruj_pravy_trojuhelnik(strana_a):
    i = 1
    while i <= strana_a:
        mezery = " " * (strana_a - i)
        hvezdicky = "*" * i
        print(mezery + hvezdicky)
        i += 1

def vygeneruj_rovnoramenny_trojuhelnik(strana_a):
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
        vysledek = vygeneruj_levy_trojuhelnik(velikost)
    elif druh == "tpp":
        vysledek = vygeneruj_pravy_trojuhelnik(velikost)
    elif druh == "tr":
        vysledek = vygeneruj_rovnoramenny_trojuhelnik(velikost)