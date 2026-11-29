def print_content(filename):
    """read the file content"""
    try:
        with open(filename) as f_obj:
            content = f_obj.read()

    except FileNotFoundError:
        # print("File does not exist")
        pass

    else:
        print(content + "\n")

filenames = ['dogs.txt', 'cats.txt', 'whale.txt', 'dolphin.txt']
for each_file in filenames:

    print_content(each_file)
    