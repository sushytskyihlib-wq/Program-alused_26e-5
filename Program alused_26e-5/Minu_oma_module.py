from math import*
def tervita(nimi:str):
    """ funktsion kasutab str formatis"""
    print(f"Tere,{nimi}")
def summa (a: int,b: int)->int:
    """ funktsion teeb summa"""
    summa=a+b
    return summa
def summa_ja_korrutis(a:float,b: float)->tuple:
    summa=a+b
    korrutis=a*b
    return summa,korrutis

käibemaks=0.24
def arvuta_käibemaks()->float:
    hind=float(input("Sisemda hind: "))
    hind_käibemaks=hind*(1+käibemaks)
    return hind_käibemaks
#anonimne funktsion
arvuta_käibemaks_lambda=lambda hind: hind*(1+käibemaks)

def fakterial(n:int)->int:
    if n<0:
        raise ValueError("kirjuta positivne täisarv")
    tulemus=1
    for i in range(2,n+1):
        tulemus*=i
    return tulemus

def fakterial_refunktsion(n:int)->int:
    if n==0:
        return 1
    return n *fakterial_refunktsion(n-1)

def squear(n:int)->int:
    if n>0:
        ümbermõõdu=n+n+n+n
        print(ümbermõõdu)
        pindal=n**2
        print(pindal)
        diagonaal=sqrt(2)*n
        print(diagonaal)
    elif n<=0:
        print("kirjutage positiivne täisarv")
    return n


def bank (a,years)->float:
    for i in range(years):
        a*=1.10
    return a


def season(n:int)->int:
    if n== 12 or 1 or 2:
        print("Talv")
    elif n== 3 or 4 or 5:
        print("Kevad")
    elif n== 6 or 7 or 8:
        print("Suvi")
    elif n== 9 or 10 or 11:
        print("Sügis")
    else:
        print("Kirjuta värtus 1-st 12-ni")
    return n