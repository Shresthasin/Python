# brothers = ('Ram', 'Hari', 'Sam', 'John')
# sisters = ('Sydney', 'Samantha', 'Alice', 'Amanda')
# siblings = brothers+sisters
# print(siblings)
# print(len(siblings))
# parents = ('Johnatahn', 'Silver')
# family_members = parents+siblings
# print(family_members)
# father,mother,*sibling=family_members
fruits = ('apple', 'banana', 'grapes')
vegetables = ('potato', 'tomato', 'brinjal')
animal_product = ('milk', 'meat', 'egg')
food_stuff_tp = fruits+vegetables+animal_product
lst = list(food_stuff_tp)
print(lst[:3])
print(lst[-3:])
del food_stuff_tp
nordic_countries = ('Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)
