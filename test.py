# for number in range(2, 9, 2):
#   print(number)
# print("showing 4 even number")
# number = 2
# if number < 8:
#   number += 2
#  print(number)
count = 0
for number in range(1, 10):
    if number % 2 == 0:
        count += 1
        print(number)
print(f'we have {count}')
