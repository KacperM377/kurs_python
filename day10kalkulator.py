from ascii_calc import ikona
# wersja rekurencyjna 
# def dodawanie(a:float,b:float):
#     wynik=a+b
#     return wynik

# def odejmowanie(a:float,b:float):
#     wynik=a-b
#     return wynik

# def mnozenie(a:float,b:float):
#     return a*b

# def dzielenie(a:float,b:float):
#     return a/b

# def wypisz(tab):
#     for przedmiot in tab:
#         print(przedmiot)

# def wybor_dzialania(pom:dict):
#     wypisz(pom.keys())
#     return input('Wybierz dzialanie ')

# def poj_dzialanie():
#     print(ikona)
#     a=float(input('Podaj pierwsza liczbe '))
#     wybor=wybor_dzialania(interfejs)
#     b=float(input('Podaj druga liczbe '))
#     x=interfejs[wybor](a,b)
#     print(x)
#     return kontynuuj(x)
    

# def kontynuuj_dzialanie(wynik):
#     wybor=wybor_dzialania(interfejs)
#     b=float(input('Podaj druga liczbe '))
#     x=interfejs[wybor](wynik,b)
#     print(x)
#     return kontynuuj(x)

# def clean():
#     print(50*'\n')

# def kontynuuj(wynik):
#     opcja=input(f'Czy chcesz kontynowac obliczenia z {wynik} ? t/n').lower()
#     if opcja=='t':
#         kontynuuj_dzialanie(wynik)
#     else:
#         clean()
#         poj_dzialanie()

# interfejs={'+':dodawanie,'-':odejmowanie,'*':mnozenie,'/':dzielenie}

# poj_dzialanie()

def dodawanie(a,b):
    return a+b
def odejmowanie(a,b):
    return a-b
def mnozenie(a,b):
    return a*b
def dzielenie(a,b):
    return a/b

dzialania={'+':dodawanie,'-':odejmowanie,'*':mnozenie,'/':dzielenie}

def czy_kontynuuowac(wynik):
    if input(f'Czy chcesz kontynuuowac z {wynik} t/n ')=='t':
        return True
    else:
        wyczysc_ekran()
        return False

def wybor_dzialania():
    for dzialanie in dzialania.keys():
        print(dzialanie)
    return input('Jakie dzialanie wybierasz ? ')

def wyczysc_ekran():
    print(50*'\n')

while True:
    x=True
    print(ikona)
    a=float(input('Podaj pierwsza liczbe: '))
    while x:
        wybor=wybor_dzialania()
        b=float(input('Podaj druga liczbe: '))
        wynik=dzialania[wybor](a,b)
        print(a,wybor,b,'=',wynik)
        x=czy_kontynuuowac(wynik)
        a=wynik

