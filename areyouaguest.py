with open('guest.txt', 'w') as file_object:
    prompt = input("Enter your name: ")
    file_object.write(prompt)
