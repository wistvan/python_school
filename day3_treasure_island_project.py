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
direction = (input("Which way do you wanna go? Type \"left\" or \"right\": ")).lower()
if direction != "left":
    print("You fall into a deep hole. So deep that you will think about your life until you reach the bottom of the hole. Game Over.")
else:
    print("You are reaching a river. What will you do?")
    what_to_do = input("Are you waiting or swimming? Type \"wait\" or \"swim\": ").lower()
    if what_to_do != "wait":
        print("You are going into the river to swim across it. But there are crocodiles. Angry and hungry crocodiles. Game Over.")
    else:
        print("While you wait, a ship is coming for you, so you can travel across the river. Then you arrived to a pretty house with 3 doors. Which door would you choose?")
        door = input("The red one? The blue one? The yellow one? Type \"red\", \"blue\" or \"yellow\": ").lower()
        if door == "red":
            print("That is no good. Red means fire, the door is hot because the fire behind it. Game Over.")
        elif door == "blue":
            print("That is no good. A huge beast is behind the door who eats you immediately. Game Over.")
        elif door == "yellow":
            print("You win! This was the right choice.")
        else:
            print("You should have chosen between those 3 doors. Instead of you are just playing. Game Over.")
