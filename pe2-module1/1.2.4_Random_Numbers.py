from random import *

print(random())
print(randint(1,5))

random_list = [x for x in range(1,60)]
print(random_list, '\n')
lucky_five = sample(random_list , 5)
print(lucky_five, '\n')
print("Sorted form of Lucky Numbers:", sorted(lucky_five))

seed(42)
print("Seeded random value (always 0.639...):", random())

