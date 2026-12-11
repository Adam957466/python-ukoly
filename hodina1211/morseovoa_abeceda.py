
# funkce, která odstraní diakritiku velkych pismen
def no_diakr(text):
    s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
    bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]
    text_vystup = ""
    j = 0
    while j < len(text):
        pismeno = text[j]
        i = 0
        while i < len(s_diakritikou):
            if pismeno == s_diakritikou[i]:
                pismeno = bez_diakritiky[i]
                break
            i += 1
        j += 1
        text_vystup += pismeno
    return text_vystup

veta = "Křovysko Malinkatý Opičí"
veta= veta.upper()
print(veta)
print(no_diakr(veta))

def morse(text):
    abeceda = [
        "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
        "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
    ]
    morseovka = [
        ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
        "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
    ]
    text_vystup =""
    y = 0
    while y < len(text):
        pismeno = text[y]
        x = 0
        while x < len(abeceda):
            if pismeno == abeceda[x]:
                pismeno = morseovka[x]
                break
            x += 1
        y += 1
    return text_vystup