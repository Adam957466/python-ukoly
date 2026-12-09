jmeno = "Adam"

i = len(jmeno) - 1
while i >= 0:
    print(jmeno[i])
    i -= 1


i = 0
jmeno2= ""
while i < len(jmeno):
    pismeno = jmeno[i]
    if i == 0:
        pismeno = "*"
    jmeno2 += pismeno
    i += 1
print(jmeno2)

jmeno = "Adam"
jmeno = jmeno.lower()
print(jmeno)

jmeno = "Adam"
jmeno = jmeno.replace("M","m")
print(jmeno)