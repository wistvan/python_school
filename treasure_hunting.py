print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
road = input("Where would you like to go? Left or right?\n").lower()
print(road)

if road == "right":
    print("You are going right for a few minutes when you hear pirates coming towards you.")
    print("They are also looking for the treasure and do not want to compete with you and they have swords.")
    print("Your journey ends here.")
elif road == "left":
    river = input("You are reaching a river. Would you like to wait if something happens or swim across the river? Wait or swim?\n").lower()
    if river == "swim":
        print("You start to swim when a shark appears and chew you in half. You did not know that a shark can swim into a river, but hey, this is my story. Your journey ends here.")
    elif river == "wait":
        print("A boat coming on the river and brings you to the other side of the river, where you find a house.")
        doors = input("This house has three doors, please choose which one will you open: red or yellow or blue?\n").lower()
        if doors == "red":
            print("As you open the door a fireball coming toward you and blew into your face. Your journey ends here.")
        elif doors == "yellow":
            print("Congratulation, you found the treasure, you won the game!")
        elif doors == "blue":
            print("A bear hides behind the door. A really angry bear. Who eats you. Your journey end here.")
        else:
            print("Wrong answer, a squirrel comes up and looking at you disappointed. Your journey ends here.")
    else:
        print("Wrong answer, a squirrel comes up and looking at you disappointed. Your journey ends here.")
else:
    print("Wrong answer, a squirrel comes up and looking at you disappointed. Your journey ends here.")