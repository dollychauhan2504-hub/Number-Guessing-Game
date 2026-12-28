# Number guessing game
# 1. System will pick a number
# 2. You need to guess
# 3. If your number is greater than system's picked number then then computer will show "Go lower" (go low, current is high)
# 4. If your number is less than system's picked number then then computer will show "Go higher" (go high, current is low)
# 4. If number is equal to the picked number then the program stops saying you guessed it.

import random

MIN_NUMBER = 0
MAX_NUMBER = 100

secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
attempts = 0

while True:
    raw_guess = input(f"Enter a number between {MIN_NUMBER} and {MAX_NUMBER}: ").strip()
    try:
        guess = int(raw_guess)
    except ValueError:
        print("Invalid input. Enter a whole number.")
        continue

    if not (MIN_NUMBER <= guess <= MAX_NUMBER):
        print(f"Out of range. Enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Too low. Try higher.")
    elif guess > secret_number:
        print("Too high. Try lower.")
    else:
        print(f"Correct! Found in {attempts} {'attempt' if attempts == 1 else 'attempts'}.")
        break
