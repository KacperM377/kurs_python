#papier kamien nozyce
import random

papier='''Papier
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)

'''
kamien='''Kamien
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''
nozyce='''Nozyczki
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''
lista=[kamien,papier,nozyce]

wybor=int(input('Wybierz 0-kamien,1-papier,2-nozyczki '))
wybor_komp=random.randint(0,2)
if wybor==wybor_komp:
    print('Remis','\nKomputer wybral\n',lista[wybor_komp],'\nTwoj wybor\n',lista[wybor])
elif wybor==2 and wybor_komp==0:
    print('Przegrales','\nKomputer wybral\n',lista[wybor_komp],'\nTwoj wybor\n',lista[wybor])
elif wybor<wybor_komp:
    print('Przegrales','\nKomputer wybral\n',lista[wybor_komp],'\nTwoj wybor\n',lista[wybor])
else:
    print('Wygrales','\nKomputer wybral\n',lista[wybor_komp],'\nTwoj wybor\n',lista[wybor])
