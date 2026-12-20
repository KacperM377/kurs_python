#kalkulator napiwkow
powitanie='Witam w kalkulatorze napiwkow'
kwota=float(input('Jaka jest wartosc calego rachunku? $'))
napiwek=int(input('Ile napiwku chcesz dac? 10, 12, czy 15? '))
liczba_osob=int(input('Na ile osob chcesz podzielic rachunek? '))
wynik=kwota*(1.0+napiwek/100)
print(f'Kazda z osob powinna zaplacic {round(wynik/5,1)}$')