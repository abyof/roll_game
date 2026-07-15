import pandas as pd
import random 
print("THIS IS A SIMPLE DICE GAME")
print("Game detail:- \n ╰┈➤The player chooses a number. \n ╰┈➤ The computer rolls a dice\n ╰┈➤ If the number matches the computer's roll the player wins🏆.\n  ╰┈➤ else the player loses.❌️")

def roll():
    return random.randint(1,6)

target = roll()
running = True
while running:
        
    choice = input("Choose stream(mode):\n A. |Computer|\n B. |Multiplayer| \n➜ ")

    if choice == "A":

        print("💻 Computer stream is selected. 💻")

        try:
                n = int(input("enter your guess(1-6):"))

                print(f"Player_guess = {n}")
                print(f"The exact guess = {target}")

                if 1<=n<=6:
                    if n == target:
                        print("🏆CONGRATULATIONS.🏆")
                        print("You Won the Game.💪")
                    else:
                        print("🖥️ Computer wins.")
                else:
                    print("please insert only numbers between 1 and 6") 
                    
                if not input("Do you want to try again ? (y/n): ").lower() == "y":
                    running = False
                    print("𝓖𝓸𝓸𝓭𝓫𝔂𝓮👋")

        except ValueError as v:
                print(f"Please insert only numbers.{v} Try again.")

    elif choice == "B":

        print(" ⚔️ Multiplayer mode is selected! ⚔️ ")
        try:   

            n = int(input("How many players are gonna play?\n➜ "))
            players = []
            guesses = []
            remarks = []

            for x in range(n):

                name = input(f"Player_({x+1})_name:")
                hint = int(input(f"{name}_guess (1-6): "))
                players.append(name)
                guesses.append(hint)
            for x,y in enumerate(guesses):
                print(f"{players[x]} guesses : {y}. ")

                if y == target:
                    remarks.append(f"✔. 🏆 {players[x]} won the game ✅.")
                else:
                    remarks.append(f"✔. ⚠️ {players[x]} loss the game ❌.")
            for x in remarks:
                 print(x)

            print(f"THE TARGET WAS {target}.")

            if not input("Do you wanna play again (y/n) ? ").lower() == 'y':
                 running = False
                 print("𝓖𝓸𝓸𝓭𝓫𝔂𝓮👋")

        except ValueError as v:
             print(f"Please insert only numbers.{v} Try again.")
        except Exception as e:
             print(f"Unexpected error occured. {e} Try again.")