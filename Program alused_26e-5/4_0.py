from random import *
# tooted=['piim','leib','või']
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
hinded=[]
for i in range(randint(1,5),randint(5,50)):
    hinne=randint(1,5)
    hinded.append(hinne)
print("Hinded:",hinded)
print("Hindete arv:",len(hinded))
keskmine=round(sum(hinded)/len(hinded),2)
print("Keskmine hinne:",keskmine)
print("Parim hinne:",max(hinded))
print("Halvin hinded:",min(hinded))
print("Viiteid on:",hinded.count(5))


