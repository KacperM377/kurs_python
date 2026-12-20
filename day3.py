#gra rpg
print(r'''                       <>
        .-"""-.       ||::::::==========
       /=      \      ||::::::==========
      |- /~~~\  |     ||::::::==========
      |=( '.' ) |     ||================
      \__\_=_/__/     ||================
       {_______}      ||================
     /` *       `'--._||
    /= .     [] .     { >
   /  /|ooo     |`'--'||
  (   )\_______/      ||
   \``\/       \      ||
    `-| ==    \_|     ||
      /         |     ||
     |=   >\  __/     ||
     \   \ |- --|     ||
      \ __| \___/     ||
      _{__} _{__}     ||
     (    )(    )     ||
 ^^~  `"""  `"""  ~^^^~^^~~~^^^~^^^~^^^~^^~^''','\nWelcome to Tresure Moon.\nYour mission is to find the tresure.')
lokacja1='''[LOKACJA 1: Rozdroże w szarym pyle]
Cienka warstwa księżycowego pyłu chrzęści pod butami. Długi, czarny cień grani dzieli pole widzenia na dwie strony. Nad horyzontem wisi ostra Ziemia, a czujnik skafandra sygnalizuje resztki sygnału nadajnika ze zaginionej sondy.

[LEFT] Zejście w głąb zacienionego jaru, gdzie skały są gładkie jak szkło po dawnych uderzeniach mikrometeorytów.

[RIGHT] Przejście wzdłuż nasłonecznionej grani, pełnej ostrych odłamków bazaltu i pęknięć.'''
lokacja2=''''[LOKACJA 2: Złom w ciszy próżni]
W półmroku wyłania się przekrzywiona gondola lądownika z rozdartym poszyciem. Wewnątrz miga pojedyncza, czerwona dioda awaryjna, a na podłodze leżą porzucone pojemniki transportowe.

[LEFT] Przeczołganie się przez wyłamany właz do ciasnej ładowni, skąd dobiega słaby, nieregularny stukot.

[RIGHT] Obejście kadłuba od strony korytarza serwisowego, prowadzącego w stronę głębszej rozpadliny. '''
lokacja3='''' [LOKACJA 3: Czarny korytarz]
Snop latarki odbija się od ciemnych, porowatych ścian dawnego kanału lawowego. Powietrze w skafandrze szumi równo, ale w wizjerze pojawia się drobny zakłóceniowy szum – skarb musi być blisko.

[LEFT] Skręt w wąski odgałęzienie pokryte srebrzystym nalotem szkliwa księżycowego.

[RIGHT] Wejście na niestabilny mostek skalny nad głęboką, nieoświetloną szczeliną.'''
lokacja4='''[LOKACJA 4: Cel misji]
W niszy osłoniętej przed promieniowaniem spoczywa hermetyczny zasobnik z wygrawerowanym symbolem ekspedycji. Zamek jest zablokowany, a na pokrywie widnieją ślady po próbach wcześniejszego otwarcia.

[LEFT] Podłączenie diagnostycznego kabla do panelu zabezpieczeń zasobnika.

[RIGHT] Użycie narzędzia mechanicznego do podważenia zaciętej pokrywy.'''

print(lokacja1)
wybor1=input('Ktory kierunek obierasz?').lower()
if wybor1=='right':
    print(lokacja2)
    wybor2=input('Ktory kierunek obierasz?').lower()
    if wybor2=='left':
        print(lokacja3)
        wybor3=input('Ktory kierunek obierasz?').lower()
        if wybor3=='left':
            print(lokacja4)
            wybor4=input('Co wybierasz tym razem?').lower()
            if wybor4=='right':
                print('Udało ci się otworzyć zasobnik. W środku znajdujesz cenne zasoby')
            elif wybor4=='leftright' or wybor4=='rightleft':
                print('Oszukujesz')
            else:
                print('Przegrales, zostales porazony pradem z panelu')
        else:
            print('Przegrales')
    else:
        print('Przegrales')
else:
    print('Przegrales')