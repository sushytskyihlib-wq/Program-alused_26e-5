import Minu_oma_module
from Minu_oma_module import*
# #tervita funktsioon kasutamine
# tervita("kasutaja")
# nimi1=input("Sisenda oma nimi: ")
# tervita(nimi1)
# #summa funktsion kasutamine 
# a=int(input("Sisenda a: "))
# b=int(input("Sisenda b: "))
# tulemus=summa(a,b)
# print(f"kahe arve summaon: ")

# tulemus_s,tulemus_k=summa_ja_korrutis
# print(f"kahe arvu summa on: {tulemus_s}")
# print(f"kahe arvu korutis on: {tulemus_k}")

# hind=float(input("Sisenda hind :"))
# hind_k_l=arvuta_käibemaks_lambda(hind)
# print(f"hind käibemaksuga (lambda) on: {hind_k_l}")

# opilased=[("mari",17),("juku",15),("anu",16)]
# print(sorted(opilased,key=lambda o:o[1]))
# print(max(opilased,key=lambda o:o[1]))

# arv=int(input("Sisenda arv: "))
# arv_f=fakterial(arv)
# print(arv_f)
# arv=int(input("Sisenda arv: "))
#         arv_f=fakterial(arv)
#         print(arv_f)
while True:
    print("Vali ülesanne 1,2,3,4,5")
    valik=input("Sisenda arv(1-5): ")
    if valik=='1':
    #ülesanne1.2
        n=int(input("Sisenda n: "))
        tulemus=squear(n)
        print(tulemus)
    elif valik=='2':
        #ülesanne 2_11
        a=float(input("Sisenda a: "))
        years=float(input("Sisenda years: "))
        b=bank(a,years)
        print(f"1 aastat pärast teil on {b}")
    elif valik=='3':
        n=int(input("Sisenda mis kuu number praegu: "))
        number=season(n)
        print(n)
