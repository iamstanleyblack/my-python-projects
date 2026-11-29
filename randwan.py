from random import randint

class Die:
    """
    prints the number of rolls for a dice and the side number that appears for each roll
    """
    def __init__(self, sides):
        self.sides = 6

    def roll_die(self):
        for i in range(10):
            num_roll = randint(1, self.sides)
            print(f"Roll {i+1}: Side Value: {num_roll}")

first_roll = Die(1)
first_roll.roll_die()
print("\n")

second_roll = Die(10)
second_roll.roll_die()
print("\n")

third_roll = Die(20)
third_roll.roll_die()
print("\n")