import random
secret_number = random.randint(1,100)
attempts = 0
print("welcome")
print("think a no between 1 and 100")
while True:
    guess = int(input ("enter your guess:"))
    attempts += 1


    if guess < secret_number:
        print("too low! try again.")

    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"correct! the number was {secret_number}. you guessed it in {attempts} tries.")
        break