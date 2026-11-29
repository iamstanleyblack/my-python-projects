opened = True
while(opened):
    prompt = input("Why do you like programming? ")
    
    if prompt != '':
        with open('programming_poll.txt', 'a') as file_object:
            file_object.write(prompt + "\n")
    
    else:
        print("You have exited the program! See you later!")
        opened = False