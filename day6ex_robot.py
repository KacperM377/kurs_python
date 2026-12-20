#kod przeprowadzajacy robota przez plotki do uzycia w linku ponizej(Reeborg's World)
# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%201&url=worlds%2Ftutorial_en%2Fhurdle1.json
def turn_right():
    for i in range(0,3):
        turn_left()
def jump_hurdle():
    move()
    turn_left()
    move()
    for i in range(0,2):
        turn_right()
        move()  
    turn_left()
while not at_goal():
    jump_hurdle()

#wersja do innego rozlozenia plotkow
#https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json
def turn_right():
    for i in range(0,3):
        turn_left()
def jump_hurdle():
    turn_left()
    move()
    for i in range(0,2):
        turn_right()
        move()  
    turn_left()
while not at_goal():
    if wall_in_front():
        jump_hurdle()
    else:
        move()

#kod dla losowego rozlozenia plotkow
#https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%204&url=worlds%2Ftutorial_en%2Fhurdle4.json

def turn_right():
    for i in range(0,3):
        turn_left()
def turn():
    for i in range(0,2):
        turn_right()
        move()
def movei():
    if front_is_clear():
        move()
    else:
        turn_left()
while not at_goal():
    if wall_on_right():
        movei()
    else:
        turn()
