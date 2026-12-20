#fizzbuzz

def czy_fizz_buzz(liczba):
    f='Fizz'
    b='Buzz'
    if liczba%3==0 and liczba%5==0:
        print(f+b)
    elif liczba%3==0:
        print(f)
    elif liczba%5==0:
        print(b)
    else:
        print(liczba)

for i in range(1,101):
    czy_fizz_buzz(i)

