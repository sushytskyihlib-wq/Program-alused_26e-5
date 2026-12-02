from random import *
from math import *
try:
    valik=input("Sisenda mis tase te tahate (1,2,3): ")
    if valik=='1':
        N = int(input("Mitu näide te lahendate?: "))
        if N > 0:
            for i in range(N):
                õige = 0
                naide = f"{randint(1, 10)} {choice(['+', '-'])} {randint(1, 10)}"
                vastus = float(input(f"{i + 1}. naide: {naide} = ")) 
                if round(vastus, 2) == round(eval(f"{naide}"),2):
                    print("õige") 
                    õige += 1
                else:
                    print("Vale")
    if valik=='2':
        N = int(input("Mitu näide te lahendasite?: "))
        if N > 0:
            for i in range(N):
                õige = 0
                naide = f"{randint(1, 50)} {choice(['+', '-', '*', '/'])} {randint(1, 25)}"
                vastus = float(input(f"{i + 1}. naide: {naide} = ")) 
                if round(vastus, 2) == round(eval(f"{naide}"),2):
                    print("õige") 
                    õige += 1
                else:
                    print("Vale")
    if valik=='3':
        N = int(input("Mitu näide te lahendasite?: "))
        if N > 0:
            for i in range(N):
                õige = 0
                naide = f"{randint(1, 100)} {choice(['+', '-', '*', '/', '**'])} {randint(1, 50)}"
                vastus = float(input(f"{i + 1}. naide: {naide} = ")) 
                if round(vastus, 2) == round(eval(f"{naide}"),2):
                    print("õige") 
                    õige += 1
                else:
                    print("Vale")            
except ValueError:
    print("kirjuta positiivne täisarv")