# print(most_populated_countries(countries_data))
# def calculate_tax(salary):
#     if salary <= 250000:
#         taxable = 0
#         remaining = salary
#     elif salary <= 500000:
#         taxable = 0.05*salary
#         remaining = salary-taxable
#     elif salary <= 1000000:
#         taxable = 0.2*salary
#         remaining = salary-taxable
#     else:
#         taxable = 0.3*salary
#         remaining = salary-taxable
#     print(f'Annual Salary={salary}')
#     print(f'taxable amount={taxable}')
#     print(f'remaining amount={remaining}')


# salary = float(input('Enter amount:'))
# calculate_tax(salary)

# def add_two_numbers(a, b):
#     sum = a+b
#     return sum


# print(add_two_numbers(2, 3))

# def calculate_mean(x):
#     return sum(x)/len(x)


# print(calculate_mean([1, 2, 3, 4]))


# def is_prime(n):
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True


# print(is_prime(7))

def greet(name='Guest'):
    return f'Hello!,{name}'


print(greet('Sumit'))
