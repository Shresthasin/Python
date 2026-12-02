import random
secret = random.randint(1, 100)
print("I am thinking of a number between 1 to 100")
print("Can you guess it?")
guess = 0
count = 0
while guess != secret:
    guess = int(input("Guess:"))
    distance = abs(guess-secret)
    count += 1
    if guess < secret and distance <= 10:
        print("low")
    elif guess < secret:
        print("Too low")
    elif guess > secret and distance <= 10:
        print("High")
    elif guess > secret:
        print("Too high")
    else:
        print(f"You got it the secret is {guess}")
print(f'It took you {count} guesses')
