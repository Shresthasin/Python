# your_age = int(input("Enter your age:"))
# my_age = int(input("Enter my age:"))
# diff = abs(my_age-your_age)
# if my_age > your_age:
# if diff > 1:
# print(f'I am {diff} years older than you')
# else:
# print(f'I am {diff} year older than you')
# elif my_age == your_age:
# print("we the same age")
# else:
# if diff > 1:
# print(f'you are {diff} years older than me')
# else:
# print(f'you are {diff} year older than me')
# x = int(input("Enter number one:"))
# y = int(input("Enter number two:"))
# if x > y:
# print(f'{x} is greater than {y}')
# elif x < y:
# print(f'{y} is greater than {x}')
# else:
# print("Both equal")
# score = int(input("Enter the score:"))
# if score >= 90 and score < 100:
# print("A")
# elif score >= 80 and score < 90:
# print("B")
# elif score >= 70 and score < 80:
# print("C")
# elif score >= 60 and score < 70:
# print("D")
# else:
# print("F")
# autumn = ['september', 'october', 'november']
# winter = ['december', 'january', 'february']
# spring = ['march', 'april', 'may']
# summer = ['june', 'july', 'august']
# month = input('Enter the month:')
# if month in autumn:
# print("autumn")
# elif month in winter:
# print('winter')
# elif month in spring:
# print('spring')
# else:
# print("summer")
# fruits = ['banana', 'orange', 'mango', 'lemon']
# fruit = input("enter a fruit:")
# if fruit in fruits:
# print("already exist")
# else:
# fruits.append(fruit)
# print(fruits)
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
if 'skills' in person:
    if 'JavaScript' and 'React' in person['skills']:
        print("He is a front end developer")
    # skills = person['skills']
    # middle = len(skills)//2
    # print(skills[middle])
    # if 'Python' in person['skills']:
        # print('true')
        # print(person['skills'])
