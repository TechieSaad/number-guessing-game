import random
number = random.randint(1, 100)
guess = 0
attempts = 0
while guess != number:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
        attempts += 1
    except ValueError:
        print("Please enter a valid number.")
        continue
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the correct number.")
        print(f"It took you {attempts} attempts to guess the number.")