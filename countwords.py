def count_words(filename):
    """taking the files I provide to it an then counting the number of times a certain words appears"""
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()

    except FileNotFoundError:
        print(f"The file '{filename}' does not exist.")

    else:
        # contents.lower().count('the')
        print(f"The word 'the' appears {contents.lower().count('the')} times in '{filename}'")

filenames = ['tuzuntale.txt', 'novisitors.txt']
for filename in filenames:
    count_words(filename)