from ascii_blackjack import ikona
import random

typy_kart={'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'A':11}

class karta:
    def __init__(self,symbol,wartosc):
        self.symbol=symbol
        self.wartosc=wartosc

def przygotuj_talie(karty):
    talia=[]
    for i in karty:
        for j in range(0,4):
            x=karta(i,karty[i])
            talia.append(x)
    return talia

def wybierz_karty(lista:list,liczba):
    pom:list=[]
    for i in range(0,liczba):
        wybor=random.choice(lista)
        lista.remove(wybor)
        pom.append(wybor)
    return pom

def wypisz_karty(karty:list):
    pom:list=[]
    for i in karty:
        pom.append(i.symbol)
    return pom

def zlicz_pkt(karty:list):
    suma=0
    for i in karty:
        suma+=i.wartosc
    if 'A' in wypisz_karty(karty) and suma>21:
        return suma-10
    return suma

def wypisz_dane(karty_gracza,karty_komputera):
    print('Twoje karty',wypisz_karty(karty_gracza),' suma punktow ', zlicz_pkt(karty_gracza))
    print('Karty komputera',wypisz_karty(karty_komputera),' suma punktow ',zlicz_pkt(karty_komputera))

def wyczysc_ekran():
    print(50*'\n')

while 1:
    if input('Czy chcesz zagrac w Blackjacka? t/n ')=='n':
        break
    else:
        wyczysc_ekran()

    print(ikona,"\nWitaj w Blackjack'u")

    talia=przygotuj_talie(typy_kart)
    karty_gracza=wybierz_karty(talia,2)
    karty_komputera=wybierz_karty(talia,1)

    while zlicz_pkt(karty_gracza)<21:
        wypisz_dane(karty_gracza,karty_komputera)
        if input('Czy chcesz dobrac karte? t/n: ')=='t':
                karty_gracza+=wybierz_karty(talia,1)
        else:
            break

    while zlicz_pkt(karty_komputera)<17:
        karty_komputera+=wybierz_karty(talia,1)

    wypisz_dane(karty_gracza,karty_komputera)

    if zlicz_pkt(karty_gracza)>21 or zlicz_pkt(karty_komputera)>zlicz_pkt(karty_gracza) and zlicz_pkt(karty_komputera)<=21:
        print('Przegrales')
    elif zlicz_pkt(karty_gracza)==zlicz_pkt(karty_komputera) and zlicz_pkt(karty_gracza)<=21:
        print('Remis')
    elif zlicz_pkt(karty_gracza)>zlicz_pkt(karty_komputera) and zlicz_pkt(karty_gracza)<=21 or zlicz_pkt(karty_gracza)<=21 and zlicz_pkt(karty_komputera)>21:
        print('Wygrales')





