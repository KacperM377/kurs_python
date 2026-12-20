#https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=test&url=user_world%3Atest
#kod do szukania wyjscia z labiryntu
#dwie wersje rozniace sie sposobem zapobiegania zawieszaniu na otwartej przestrzeni
def turn_right():
    for i in range(0,3):
        turn_left()
  
# def open_field_guard():
#     open_field_counter=0
#     for i in range(0,4):
#         if not wall_on_right():
#             open_field_counter+=1
#             turn_left()
#     if open_field_counter==4:
#         while not wall_in_front() and not at_goal():
#             move()
# open_field_guard()  

right=0
while not at_goal():
    if wall_in_front() or wall_on_right():
        right=0
    if front_is_clear():
        move()
        if not wall_on_right() and right<2:
            turn_right()
            right+=1
    else:
        turn_left()
