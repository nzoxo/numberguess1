import random

#Pick a random number between 1 and 20
secret_number = random.randint(1, 20)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 20.")

#Look until the player guesses it right
while True:
    guess = input("Take a guess: ")

    # Check if input is a number
    if not guess.isdigit():
        print("Please enter a number, not text!")
        continue

    guess = int(guess)

    if guess < secret_number:
        print("Tow low! Try again")
    elif guess > secret_number:
        print("Too high! Try again")
    else:
        print(" You guessed it yayy! The number was", secret_number)
        break