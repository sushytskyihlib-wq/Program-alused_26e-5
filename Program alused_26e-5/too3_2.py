from random import *
from math import *
try : # 4 Ülesanne
    valik=int(input("Sisenda mis tase te tahate (1,2,3): "))# 1plesanne
    if 0<valik<4:# 4 ülesanne
        if valik=='1': #1 ülesanne
            N = int(input("Mitu näide te lahendate?: ")) # 5 ülesanne algus
            if N > 0:
                for i in range(N): # 5 ülesanne lõpus
                    õige = 0
                    ulesanne = f"{randint(1, 10)} {choice(['+', '-'])} {randint(1, 10)}"#2 ülesanne
                    vastus = float(input(f"{i + 1}. ulesanne: {ulesanne} = ")) 
                    if round(vastus, 2) == round(eval(f"{ulesanne}"),2):
                        print("õige") # algus 3 ülesanne
                        õige += 1
                    else:
                        print("vale")# lõpuks 3 ulesanne
                    print("*****Kokku võtte*****") # algus 6 ülesanne
                    print(f"Kokku õigusi vastusi on {õige} / {N}")
                    protsent=(õige/N*100)
                    print(f" Õigesti tehtud {protsent}%")
                    if 60> protsent >0:
                        print("Hind 2")
                    elif 75> protsent >=60:
                        print("Hind 3")
                    elif 90> protsent>=75:
                        print("Hind 4")
                    elif 100>=protsent>=90:
                        print("Hind 5") #lõpus 6 ülesanne
        if valik=='2':#1 ülesanne
            N = int(input("Mitu näide te lahendasite?: ")) # 5 ülesanne algus
            if N > 0:
                for i in range(N): # 5 ülesanne lõpus
                    õige = 0
                    ulesanne = f"{randint(1, 50)} {choice(['+', '-', '*', '/'])} {randint(1, 25)}"#2 ülesanne
                    vastus = float(input(f"{i + 1}. ulesanne: {ulesanne} = ")) 
                    if round(vastus, 2) == round(eval(f"{ulesanne}"),2):
                        print("õige") # algus 3 ülesanne
                        õige += 1
                    else:
                        print("vale")# lõpuks 3 ulesanne
                    print("*****Kokku võtte*****") # algus 6 ülesanne
                    print(f"Kokku õigusi vastusi on {õige} / {N}")
                    protsent=(õige/N*100)
                    print(f" Õigesti tehtud {protsent}%")
                    if 60> protsent >0:
                        print("Hind 2")
                    elif 75> protsent >=60:
                        print("Hind 3")
                    elif 90> protsent>=75:
                        print("Hind 4")
                    elif 100>=protsent>=90:
                        print("Hind 5") #lõpus 6 ülesanne
        if valik=='3':#1 ülesanne
            N = int(input("Mitu näide te lahendasite?: ")) # 5 ülesanne algus
            if N > 0:
                for i in range(N): # 5 ülesanne lõpus
                    õige = 0
                    ulesanne = f"{randint(1, 100)} {choice(['+', '-', '*', '/', '**'])} {randint(1, 50)}"#2 ülesanne
                    vastus = float(input(f"{i + 1}. ulesanne: {ulesanne} = ")) 
                    if round(vastus, 2) == round(eval(f"{ulesanne}"),2):
                        print("õige") # algus 3 ülesanne
                        õige += 1
                    else:
                        print("vale")  # lõpuks 3 ulesanne
                    print("*****Kokku võtte*****") # algus 6 ülesanne
                    print(f"Kokku õigusi vastusi on {õige} / {N}")
                    protsent=(õige/N*100)
                    print(f" Õigesti tehtud {protsent}%")
                    if 60> protsent >0:
                        print("Hind 2")
                    elif 75> protsent >=60:
                        print("Hind 3")
                    elif 90> protsent>=75:
                        print("Hind 4")
                    elif 100>=protsent>=90:
                        print("Hind 5") #lõpus 6 ülesanne
    else:
        print(" kirjuta täis arv suurem kui 0 aga vähem kui 4")
except ValueError:
    print("kirjuta täisarv suurem kui 0 aga vähem kui 4")