# main.py file
# from mymodule import generate_full_name, sum_two_nums, person, gravity
# import mymodule
# print(mymodule.generate_full_name('Asabeneh', 'Yetayeh'))  # Asabeneh Yetayeh
# main.py file
# print(generate_full_name('Asabneh', 'Yetayeh'))
# print(sum_two_nums(1, 9))
# mass = 100
# weight = mass * gravity
# print(weight)
# print(person['firstname'])
# import sys
# print(sys.argv[0], argv[1],sys.argv[2])  # this line would print out: filename argument1 argument2
# print('Welcome {}. Enjoy  {} challenge!'.format(sys.argv[1], sys.argv[2]))
# import random
# import string
# characters = string.ascii_letters+string.digits


# def user_id_gen_by_user():
#     num_char = int(input('Enter number of character:'))
#     num_ids = int(input('Enter number of ids:'))
#     for i in range(num_ids):
#         user_name = ''.join(random.choice(characters)for _ in range(num_char))
#         print(user_name)


# print(user_id_gen_by_user())

# import string
# import random


# def rgb_color_gen():
#     r = random.randint(0, 255)
#     g = random.randint(0, 255)
#     b = random.randint(0, 255)
#     print(f'rbg({r},{g},{b})')


# rgb_color_gen()

# import string
# import random
# list = ['A', 'B', 'C', 'D', 'E', 'F']


# def list_of_hexa():
#     number = random.randint(0, 9)
#     letter = random.choice(list)
#     print(F'hexadecimal is {number}{letter}')
#     no_col=int(input("number of color to generate:"))
#     for i in range(no_col):
#         hexa='#'.join(random.choice())


# list_of_hexa()
import random


def list_of_hexa_colors():
    hexa = '0123456789abcdef'
    num = int(input('How many colors? '))
    colors = []
    for _ in range(num):
        color = '#' + ''.join(random.choice(hexa) for _ in range(6))
        colors.append(color)
    return colors


print(list_of_hexa_colors())
