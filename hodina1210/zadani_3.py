
cisla = [4, 7, 2, 7, 9, 7, 1]


i = len(cisla) - 1
while i >= 0:
    print(cisla[i])
    i -= 1


i = 0
cisla2= ""
while i < len(cisla):
    cislo = cisla[i]
    if i == 0:
        cislo = "*"
    cisla2 += cislo
    i += 1
print(cisla2)