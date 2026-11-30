# ülesanne 4
print("*** Arvu uurimine ***")#panin "
print()
while True:# panin :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0: # kustutasin ära " "
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0
    tagurpidi = 0 # teen uus märk
    while b > 0:
        number = b % 10 #kustutasin ära / ja panin %
        summa += number #muutub +=
        if number > suurim:
            suurim = number
        tagurpidi = tagurpidi * 10 + number
        b = b // 10
    print(f"Numbrite summa: {summa}")# panin f ja {}
    if summa%3==0 : # panen 4 rõdu 
        print(f"See number on saa jagatud 3-ga")
    else:
        print("See arv ei saa 3-ni jagada")
    print("Suurim number:", suurim)
    print()
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")
#ülesanne 5
print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = abs(int(input("Sisesta täisarv => ")))# panin ) ja kustutasin ära (
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a==0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c=b=a #kustutasin = 2 korda
    paaris =0 # kustutasin ära =
    paaritu = 0 # kustutasin ära =
    while b > 0:
         if b % 2 == 0:# panin teine =
             paaris += 1#panin +=
         else:
             paaritu += 1#panin +=
         b = b // 10
    
    print("Paaris:",paaris)#panin koma
    print("Paaritu:",paaritu)#panin koma
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b=0
    while a > 0:#panin :
        number = a % 10
        a = a // 10
        b = b * 10
        b += number #kustutasin ära 
    print("*Pööratud* arv", b)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi")#kustutasin ( ära
    print()
    loendur=0
    suurim=0
    if c % 2 == 0: #panin teine =
        print(f"{c} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{c} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    while c != 1:
        loendur+=1
        if c>suurim:
            suurim=c
        if c % 2 == 0:#panin teine =
           c = c / 2
        else:
           c = (3*c + 1) / 2
        print(int(c), end=" ")
    print()
    print("Teoreem on tõestatud")# kustutasin ära' '
    print(f"Saame {loendur}")
    print("Suurim jadas: ", int(suurim))