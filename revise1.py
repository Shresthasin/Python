import random
secret = random.randint(1, 100)
guess = 0
count = 0
print("Can you guess the number in 5 tries!")
while guess != secret:
    guess = int(input('Enter guess:'))
    distance = abs(guess-secret)
    count += 1
    if guess < secret and distance <= 10:
        print("low")
    elif guess > secret and distance <= 10:
        print("high")
    elif guess < secret:
        print("too low")
    elif guess > secret:
        print("too high")
    else:
        print("You got it")
    if count == 5:
        print("you failed")
        break
print(count)
print(f'The secret is {secret}')
