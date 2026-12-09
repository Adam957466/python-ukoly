cislo = 15455

cislo_text = str(cislo)

#   print(cislo_text[len(cislo_text)-1])

ciferny_soucet = 0
i = 0
while i < len(cislo_text):
    cifra = int(cislo_text[i])
    ciferny_soucet += cifra
    i += 1
print(ciferny_soucet)