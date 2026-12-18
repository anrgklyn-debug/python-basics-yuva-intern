# Task 3: 'Guess the number' game using a while loop and the random module
import random

secret = random.randint(1, 100)
tries = 0

print("Guess the number between 1 and 100!")

while True:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    tries += 1

    if guess > secret:
        print("Too high! Try again.")
    elif guess < secret:
        print("Too low! Try again.")
    else:
        print(f"Correct! You guessed the number in {tries} tries.")
        break
