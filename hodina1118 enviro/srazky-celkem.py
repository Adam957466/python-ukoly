import urllib.request
url = "https://voskh.cz/envirotyden/index.php?lokalita=kutnahora"

odpoved = urllib.request.urlopen(url)   # zahájení komunikace (odkaz na komunikační objekt)
pocet_dni = 0
celkem_srazek = 0
radek = odpoved.readline()   # přečtení bajtů (až do kodu 13 )

while bool(radek):
    text_radek = radek.decode("utf-8")    # string
    denni_srazky = float(text_radek)     # float číslo
    if denni_srazky >= 0:
        celkem_srazek += denni_srazky
        pocet_dni += 1
    radek = odpoved.readline()




odpoved.close()    #ukončení komunikace
print(celkem_srazek / pocet_dni)