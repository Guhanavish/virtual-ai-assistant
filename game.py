# game.py
# Number guessing game with a fixed attempt limit (FR-09)

import random


def play_guessing_game(user_name):
    min_num = 1
    max_num = 20
    max_tries = 5

    secret = random.randint(min_num, max_num)
    tries_left = max_tries

    print(f"Assistant: I'm thinking of a number between {min_num} and {max_num}. You have {max_tries} tries.")

    while tries_left > 0:
        guess_text = input(f"Guess a number ({tries_left} tries left, or type 'quit'): ").strip().lower()

        if guess_text == "quit" or guess_text == "exit":
            return f"Game stopped, {user_name}. The number was {secret}."

        try:
            guess = int(guess_text)
        except ValueError:
            print("Assistant: Please enter a valid whole number (try not counted).")
            continue

        if guess < min_num or guess > max_num:
            print(f"Assistant: Stay between {min_num} and {max_num} (try not counted).")
            continue

        tries_left = tries_left - 1

        if guess == secret:
            used = max_tries - tries_left
            return f"Nice job, {user_name}! You guessed {secret} in {used} tries."
        elif guess < secret:
            print("Assistant: Go higher!")
        else:
            print("Assistant: Go lower!")

    return f"Out of tries, {user_name}! The number was {secret}. Type 'game' to play again."
