#aqui intentare usar la nomenclatura f-string

play = 1

while play == 1:

    import random

    player = input("Choose rock, paper or scissors: ")

    if player in ["rock", "paper", "scissors"] :
        print(f"you chose {player}")

        computer = random.choice(["rock", "paper", "scissors"])
        print(f"The computer chose: {computer}")

        if player == computer:
            print(f"draw")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "rock" and computer == "paper":
            print(f"you loose :(")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "rock" and computer == "scissors":
            print(f"you win!")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "paper" and computer == "rock":
            print(f"you win!")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "paper" and computer == "scissors":
            print(f"you loose :(")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "scissors" and computer == "rock":
            print(f"you loose :(")
            play = int(input("write 1 to play again, write 0 to stop playing: "))
        elif player == "scissors" and computer == "paper":
            print(f"you win!")
            play = int(input("write 1 to have another try, write 0 to stop playing: "))
    else:
        print(f"invalid option")
        play = int(input("write 1 to play again, write 0 to stop playing: "))

print(f"ok, bye xx.")

import os
os.system("cls")