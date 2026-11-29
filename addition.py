while (1):
    try:
        first_number = int(input("Enter the first number: "))
        second_number = int(input("Enter the second number: "))


        result = first_number + second_number

    except ValueError:
        print("This is not a number. Please input a number")


    else:
        print(f"Congratulations🎊!! The result is {result}")