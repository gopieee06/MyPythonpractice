import random
LIVES = 0
LEVEL_DIFFICULTY = int(input("Choose difficulty level (0 for easy, 1 for hard): "))
LEVEL_EASY = 0
LEVEL_HARD = 1 
if LEVEL_DIFFICULTY == LEVEL_EASY:
    LIVES = 10
elif LEVEL_DIFFICULTY == LEVEL_HARD:
    LIVES = 5
else:
    print("Invalid difficulty level. Please choose 0 for easy or 1 for hard.")
    exit()

targetNumber = random.randint(1,50)
while LIVES >= 0:
    if LIVES == 0:
        print("------Game Over------")
        print("\n\nYou have no lives left.")
        print(f"The correct number was {targetNumber}.")
        print("------You lose the game!!!------")
        break
    elif LIVES >0:
        print(f"You have {LIVES} lives to guess the number.")
        guessNumber = int(input("Guess a number between 1 to 50: "))
        if guessNumber < targetNumber:
            print(f"Your Guess is too low {guessNumber}.")
            LIVES -= 1
        elif guessNumber > targetNumber:
            print(f"Your Guess is too High {guessNumber}." )
            LIVES -= 1
        elif guessNumber == targetNumber:
            print(f"Your Guess is correct {guessNumber}.")
            print("------Success You won!!!------")
            break