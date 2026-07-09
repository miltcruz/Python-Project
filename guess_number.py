import random

def guess_number():
    secret_number: int = random.randint(1, 10)
    print(secret_number)  # For testing purposes, you can remove this line in production

    guess: int = 0

    while guess != secret_number:
        guess_input: str = input("Guess a number between 1 and 10: ").strip()

        if not guess_input.isdigit():
            print("Invalid input. Please enter a valid number.")
            continue

        guess = int(guess_input)

        if not 1 <= guess <= 10:
            print("Please guess a number within the range of 1 to 10.")
            continue


        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the correct number.")



guess_number()