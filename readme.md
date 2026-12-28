# Number Guessing Game

A simple command-line Python game where you guess a random number picked by the system.

## How It Works

1. The system picks a random whole number between `0` and `100` (inclusive).
2. You enter a guess.
3. If your guess is higher than the target, the program tells you to try lower.
4. If your guess is lower than the target, the program tells you to try higher.
5. Once you match the number, the program stops and prints how many attempts it took.

## Features

- Handles non-integer input without crashing
- Rejects guesses outside the `0`–`100` range
- Tracks total attempts

## Requirements

- Python 3 (uses only the built-in `random` module)

## Run

```bash
python guess.py
```