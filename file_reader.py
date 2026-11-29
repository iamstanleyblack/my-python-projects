filename = 'pi_digits.txt'

with open(filename) as file_object:
    lines = file_object.readlines() #taking each line from the file and storing them in a list
    #We can continue working with this list even after this block ends

for line in lines: # Use a for loop to print each line from the lines list, essentially working with the list even outside th block
    print(line.rstrip())