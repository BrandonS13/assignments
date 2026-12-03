#I learned how to generate random numbers using randint

from random import randint
class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        print(randint(1, self.sides))
die = Die()

print("6-sided die:")
for roll in range(10):
    die.roll_die()

die = Die(10)

print("10-sided die:")
for roll in range(10):
    die.roll_die()

die = Die(20)

print("20-sided die:")
for roll in range(10):
    die.roll_die()