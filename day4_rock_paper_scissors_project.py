import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choices = [rock, paper, scissors]
computers_choice = random.choice(choices)

users_choice = input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors: \n")

if users_choice == "0":
    print(rock)
    print("Computer chose: ")
    print(computers_choice)
    if computers_choice == rock:
        print("It's a draw!")
    elif computers_choice == paper:
        print("You lose!")
    else:
        print("You win!")
elif users_choice == "1":
    print(paper)
    print("Computer chose: ")
    print(computers_choice)
    if computers_choice == rock:
        print("You win!")
    elif computers_choice == paper:
        print("It's a draw!")
    else:
        print("You lose!")
elif users_choice == "2":
    print(scissors)
    print("Computer chose: ")
    print(computers_choice)
    if computers_choice == rock:
        print("You lose!")
    elif computers_choice == paper:
        print("You win!")
    else:
        print("It's a draw!")
else:
    print("Please choose a number between 0 to 2!")
