from random import *
# tooted=['piim','leib','või'] #eelmine töö
# print("Tooted enne muutmis:", tooted)
# tooted.append('just')
# print("Tooded pärast justu lisandamist:",tooted)
# tooted.insert(0,'munad')#insert = laine ja kooredenatis
# print("Tooded pärast munad lisandamist:",tooted)
# tooted.remove('või')# emalda või
# print("Tooded pärast emalda või:",tooted)
# tooted.sort()
# for i, toode in enumerate(tooted,1):# tähendab et loendamine et loendamine algab 1-st
#     print(f"{i}. {toode}")
# print("Tooted kokku: ",len(tooted))
# hinnad=[]
# for toode in tooted:
#     hind=round(uniform(0.5,3),2)
#     hinnad.append(hind)
# print("Tere tulemast Tooted ja hinnad: ")
# for i in range(len(tooted)):
#     print(f"{tooted[i]}: {hinnad[i]} €")
#     arve=[]#praegu on tühi 
#     kokku=0
# for ost in tooted:
#     while True:
#         vastus=input(f"kas soovid osta {ost}? (jah/ei): ").strip().lower()
#         if vastus in ['jah', 'ei']:
#             break
#         else:
#             print("palun sisenda 'jah' või 'ei'.")
#     if vastus=='jah':
#         while True:
#             kogus =input(f"kui palju {ost} te soovote?")
#             break
#         else:
#             print("Palun sisenda positiivne täisarv")
#     summa=kogus*hinnad[tooted.index(ost)]
#     kokku+=summa
#     print(f"Osted: {kogus} x {ost} = {summa:.2f} €")
#     arve.append((ost,kogus,hinnad[tooted.index(ost)],summa))#append добавит в конец списка
# print(f"\nArve nr {randint(1000,999999)}")
# for ost,kogus,hind,summa in arve:
#     print(f"{ost}:{kogus} x {hind:.2f}€ = {summa:.2f}€")
# print(f"Kokku:{kokku:.2f}€")
# hinded=[]
# for i in range(randint(1,5),randint(5,50)):
#     hinne=randint(1,5)
#     hinded.append(hinne)
# print("Hinded:",hinded)
# print("Hindete arv:",len(hinded))
# keskmine=round(sum(hinded)/len(hinded),2)
# print("Keskmine hinne:",keskmine)
# print("Parim hinne:",max(hinded))
# print("Halvin hinded:",min(hinded))
# print("Viiteid on:",hinded.count(5))

while True:
    print("Vali ülesanne 1,2,3,4,5")
    valik=input("Sisenda arv(1-5): ")
    if valik=='1':
    # Uus töö 4_1
    #ülesanne2.2:nimed
        nimed_1=['Andre','Martin','Nikita','Dima','Dima','Andre']#tee leht 
        nimed_1.remove('Andre')#see funktsion kustutab ära lehest mida ma kirjutan 
        nimed_1.remove('Dima')#see funktsion kustutab ära lehest mida ma kirjutan
        nimed_1.sort()#see funktsion sotirerib vähemast suuremini
        print(nimed_1)#print leht
    elif valik=='2':
    #2.3:vanus
        vanus=[18, 19, 32, 41, 52, 12]#teeb lehi kus on kõik vanused
        print(vanus)#kirjutab kõik vanused
        print("Maximaalne vanus on:",max(vanus))#kirjutab maximaalne vanus 
        print("Minimaalne vanus on:",min(vanus))#kirjutab miniimaalne vanus
        print("Summa on:",sum(vanus))#kirjutab summa 
        keskmine=int(round(sum(vanus)/len(vanus),2))#lahendab keskmine
        print("Keskmine on:",keskmine)#kirjutab keskmine
    elif valik=='3':
    #2_1:nimed_sisendamine
        nimed=[]
        for i in range(5):
            nimi=input(f"Sisenta {i+1}")
            if nimi.isalpha():
                nimed.append(nimi)
        vimane_nimi=nimed[-1]
        nimed.sort()
        print(nimed)
        print("Vimane nimi:",vimane_nimi,"või",nimi)
        while True:
            võimalus=input("Kas soovid mõnda nime muuta? (jah/ei): ")
            if võimalus=='jah':
                print("Eemaldame indeksi järgi")
                nr=int(input("Sisesta indexi number (1-5)"))
                if 1 <= nr <= len(nimed):
                    nimed.pop(nr-1)
                    print("Nimekiri pärast eemaldamist: ",nimed)
                    nimi=input("Sisesta uus nimi: ")
                    if nimi.isalpha():
                        nimed.insert(nr-1,nimi)
                        print("Nimekeri pärast lisamist: ",nimed)
                    else:
                        print("Sisenda nimi ainult tähtega")
                else:
                    print("vale indeks")
                    break
            elif võimalus=='ei':
                print("nimed jäi mutuda:")
                break
            else:
                print("Vale sisend")
    elif valik=='4':
        # 3 Ülesanne
        for i in range(randint(1,25)):
            taht=randint(1,10)
            täht=taht*'*'
            print(täht)
    elif valik=='5':
        #Ülesanne 6
        taht=[]
        for i in range(1,15):
            arv=randint(1,100)
            taht.append(arv)
        print(taht)
        print(max(taht))
        keskmine=int(round(max(taht)/len(taht),2))
        print(pop(taht))