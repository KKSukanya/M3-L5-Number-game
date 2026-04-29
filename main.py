# 1) Import random module
import random

# 2) Control variable
playing = True

# 3) Generate random number (as string)
number = str(random.randint(0, 9))

# 4) Instructions
print("Welcome to the Guessing Game!")
print("Guess a number between 0 and 9")

# 5) Game loop
while playing:
    guess = input("Enter your guess: ")

    # 6) Check guess
    if number == guess:
        print("🎉 You won!")
        print("The secret number was:", number)
        break   # end game

    # 7) Wrong guess
    else:
        print("❌ Wrong guess, try again!")