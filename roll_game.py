import random 
attempt_made_1 = 0
attempt_left_1 = 3
attempt_made_2 = 0
attempt_left_2 = 3

print("\t'Welcome to the number guessing game!'\n\t'You have 3 attempts to guess a number'\n\tbetween 1 and 6. Good luck!\n")
print("-----------'Let's start the game!'-----------\n")

choice = int(input("Choose a player (solo or multiplayer): \n1.Solo.\n2.Multiplayer.\n----->"))

if choice == 1:
    
    while attempt_made_1 < attempt_left_1:
        def roll():
            return random.randint(1,6)
        target = roll() 
        try:
            guess = int(input(f"Enter your guess (1-6):"))
            if 1<=guess<=6:
                if guess == target:
                    print("Congratulations! you got it right!")
                    break
                else:
                    print("Wrong guess! Try agin.")
                    attempt_made_1 += 1
                    print(f"{attempt_left_1 - attempt_made_1} attempts left.")
            else:
                print("Invalid input! Please enter a number between 1 and 6.")
                attempt_made_1 += 1
                print(f"{attempt_left_1 - attempt_made_1} attempts left.")
        except ValueError:
            print("Invalid input! only number are allowed. example: 1-6")
            attempt_made_1 += 1
            print(f"{attempt_left_1 - attempt_made_1} attempts left.")
elif choice == 2:
    while attempt_made_2 < attempt_left_2:
        def roll():
            return random.randint(1,6)
        target = roll()
        try:
            guess_1 = int(input("Player 1, enter your guess (1-6):"))
            guess_2 = int(input("Player 2, Enter your guess (1-6):"))
            if 1<=guess_1<=6 and 1<=guess_2<=6:
                if guess_1 == target:
                    print("🏆Player 1, Congratulations. you got it right.")
                    break
                elif guess_2 == target:
                    print("🏆Player 2, Congratulations. you got it right.") 
                    break   
                else:
                    print("wrong guess! Try again.")            
                    attempt_made_2 -= 1
                    print(f"{attempt_left_2 - attempt_made_2} attempts left.")
        except ValueError:
            print("invalid input. only numbers are allowed.")        
            attempt_left_2 -= 1
            print(f"{attempt_left_2 - attempt_made_2} attemtps left.")
else:
    print("Invalid choice!")
    
print(f"The number was", target)


