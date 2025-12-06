import random
number = random.randint(1, 100)
guess = 0
attempts = 0

while guess != number:
    guess = int(input("Enter guess: "))
    attempts += 1

    if guess < number:
        print("Guess higher!")
    elif guess > number:
        print("Guess lower!")
    else:
        print("Congratulations! You guessed it!")
        print("Total attempts:", attempts)
