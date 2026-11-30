import json

filename = 'numstore.json'

try:
    with open(filename) as f_obj:
        favnumber = json.load(f_obj)

except FileNotFoundError:
    favnumber = input("What is your favorite number? ")
    with open(filename, 'w') as f_obj:
        json.dump(favnumber, f_obj)
        print("We'll remember that your favorite number is " + favnumber + " when you come back.")

else:
    print("Welcome back! Your favorite number is " + favnumber)