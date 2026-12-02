import random
while True:
    yn = input('Roll dice(y/n):')
    if yn.lower() == 'yes':
        num = int(input('Enter the number of dice(1-3):'))
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        dice3 = random.randint(1, 6)
        if num == 1:
            print(f'You rolled {dice1}')
            print()
        elif num == 2:
            total1 = dice1 + dice2
            print(f'You rolled {dice1, dice2}')
            print(f'Total : {total1}')
            print()
        elif num == 3:
            total2 = dice1 + dice2 + dice3
            print(f'You rolled {dice1, dice2, dice3}')
            print(f'Total : {total2}')
            print()
        else:
            print('You can only roll 3 dice in a turn')
            print()
    else:
        print('Thanks for playing')
        break
