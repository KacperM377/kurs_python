import string

alfabet=string.ascii_lowercase

def walidacja_klucza(klucz:int):
    klucz%=len(alfabet)
    return klucz

def szyfr_cezara(klucz:int,slowo:str):
    zaszyfrowane:str=''
    for znak in slowo:
        if znak not in alfabet:
            zaszyfrowane+=znak
        else:
            id=alfabet.index(znak)
            zaszyfrowane+=alfabet[walidacja_klucza(id+klucz)]
    return zaszyfrowane

def funkcja_input(parametr):
    klucz_szyfru=int(input('Klucz: '))
    wiadomosc=input('Wiadomosc: ')
    print(szyfr_cezara(parametr*klucz_szyfru,wiadomosc))

while 1:
    print('Witam w narzedziu do szyfrowania i deszyfrowania szyfrem Cezara')
    opcja=input('Aby szyfrować wpisz -szyfruj-. Jeśli chcesz deszyfrować wpisz -deszyfruj-.\n')
    if opcja=='szyfruj' or opcja=='-szyfruj-':
        funkcja_input(1)
    elif opcja in ('deszyfruj','-deszyfruj-'):
        funkcja_input(-1)
    kontynuuj=input('Jeśli chcesz jeszcze raz wpisz -tak-. W innyn wypadku -nie-.\n')
    if kontynuuj=='nie':
        break