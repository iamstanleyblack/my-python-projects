def count_words(filename):
    """Counting the approximate number of words in a file"""
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()

    except FileNotFoundError:
        # print("Sorry, the file " + filename + " does not exist.")
        pass

    else:
        # Count approximate number of words in the file.
        words = contents.split()
        num_words = len(words)
        print("The file " + filename + " has about " + str(num_words) + " words." + "\n")

filenames = ['tuzuntale.txt', 'misogyny.txt', 'novisitors.txt', 'alice.txt']

for filename in filenames:
    count_words(filename)