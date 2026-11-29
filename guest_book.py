opened = True

while(opened):
    prompt = input("Enter your name: ")
    if prompt != '':
        print(f"Welcome to the Party {prompt.title()}!")
        with open('guest_book.txt', 'a') as file_object:
               file_object.write(prompt + "\n")
        
   
    
        
    else:
        
        print("You have exited! Enjoy the party.")
        opened = False
        