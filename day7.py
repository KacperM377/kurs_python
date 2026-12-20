import random

rysunki={
0:r'''
  +---+
  |   |
      |
      |
      |
      |
=========''',

1:r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''',

2:r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''',

3:r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''',

4:r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''',

5:r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''',

6:r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========='''}


def slowo_na_podlogi(slowo,odganiete_litery):
    dlugosc=len(slowo)
    zapis_podlogami=dlugosc*'_'
    if len(odganiete_litery)!=0:
        zapis_podlogami=list(zapis_podlogami)
        for i in range(0,len(slowo)):
            if slowo[i] in odganiete_litery:
                zapis_podlogami[i]=slowo[i]
        zapis_podlogami=''.join(zapis_podlogami)
    print(zapis_podlogami)

def losowe_slow(lista):
    losowe=random.choice(lista)
    return losowe

def zaladuj_slowa(plik):
    uchwyt=open(plik,encoding='utf-8')
    lista=uchwyt.read().split(' ')
    uchwyt.close()
    return lista

def czy_wygrana(lista_odgadnietych,slowo_do_odgadniecia):
    slowo_do_odgadniecia=set(slowo_do_odgadniecia)
    if slowo_do_odgadniecia <= lista_odgadnietych:
        return True
    else:
        return False

def rysuj_szubienice(slownik_rysunkow,zdrowie_pkt):
    print(slownik_rysunkow[6-zdrowie_pkt])
    print(f'Zostało {zdrowie_pkt}/6 zdrowia')

lista_slow=zaladuj_slowa('slowa.txt')

zdrowie=6
wygrana=False
lista_odgadnietych=set()
slowo_do_dogadniecia=losowe_slow(lista_slow)

print('Witaj w grze Wisielec')

while zdrowie > 0 and not wygrana:
    poprawna_odp=False
    slowo_na_podlogi(slowo_do_dogadniecia,lista_odgadnietych)
    rysuj_szubienice(rysunki,zdrowie)
    while not poprawna_odp:
        wejscie=input('Podaj litere: ').lower()
        if wejscie in lista_odgadnietych:
            print('Już odgadłeś tą literę, spróbuj ponownie.')
        else:
            lista_odgadnietych.add(wejscie)   
            poprawna_odp=True
    if wejscie in slowo_do_dogadniecia:
        print(f'Wybrałeś {wejscie}. Udało Ci się odgadnąć litere.')
    else:
        print(f'Wybrałeś {wejscie}. Niestety litera nie znajduje się w wylosowanym słowie. Tracisz zdrowie.')
        zdrowie-=1
        if zdrowie==0:
            print('Przegrałeś!!!')
            rysuj_szubienice(rysunki,zdrowie)
    wygrana=czy_wygrana(lista_odgadnietych,slowo_do_dogadniecia)
    if wygrana:
        print(f'Wygrałeś!!! Slowo, które odgadłeś/aś {slowo_do_dogadniecia}')