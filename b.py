import os
from random import randint

while True:
    print("NEW ROUND")
    player = input("(Rock/Paper/Scissors) or type 'q' to quit: ")

    if player.lower() == 'q':
        print("Thank you for playing")
        break

    print("You choose: " + str(player))

    computer = randint(0, 2)

    if computer == 0:
        computer = "Rock"
    elif computer == 1:
        computer = "Paper"
    else:
        computer = "Scissors"

    print("Computer chooses: " + str(computer))

    if player == computer:
        print("Draw!")
    else:
        if player == "Scissors" or player == "Scissor":
            if computer == "Rock":
                print("Defeat")
            else:
                print("Victory")
        elif player == "Paper":
            if computer == "Scissors":
                print("Defeat")
            else:
                print("Victory")
        elif player == "Rock":
            if computer == "Scissors":
                print("Victory!")
            else:
                print("Defeat")
        else:
            print("Input again (Typo)")