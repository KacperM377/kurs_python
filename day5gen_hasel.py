#generator hasel
import string
import random

def wybierz(liczba,rodzaj_znakow):
    pomocnicza=random.choices(rodzaj_znakow,k=liczba)
    return pomocnicza


litery=string.ascii_lowercase
litery.split()
liczby=string.digits
liczby.split()
symbole=string.punctuation
symbole.split()

print('Witam w generatorze hasel!')
dlugosc_hasla=int(input('Z jak wielu znakow ma skladac sie twoje haslo? '))
ile_symboli=int(input('Ile symboli chcesz w hasle? '))
ile_liczb=int(input('Ile liczb chcesz w hasle? '))
liczba_liter=dlugosc_hasla-ile_symboli-ile_liczb

haslo=[]

haslo+=wybierz(ile_liczb,liczby)+wybierz(ile_symboli,symbole)+wybierz(liczba_liter,litery)
random.shuffle(haslo)
haslo=''.join(haslo)
print('Oto twoje haslo:',haslo)