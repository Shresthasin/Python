import random
adj = ["Lil", 'Big', 'Young', 'Dark', 'Ice', 'King']
noun = ['Snow', "fire", 'Flame', 'Shadow', 'Money']
name = input('name:')


def rap_name():
    return name + " " + random.choice(adj) + " " + random.choice(noun)


print(rap_name())
