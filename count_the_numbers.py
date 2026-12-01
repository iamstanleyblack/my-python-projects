from collections import Counter

def get_most_frequent(file_path, top_n=1):
    with open(file_path, 'r') as file:
        numbers = [int(num) for num in file.read().split()]
    counts = Counter(numbers)
    return counts.most_common(top_n)
def get_least_frequent(file_path, top_n=1):
    with open(file_path, 'r') as file:
        numbers = [int(num) for num in file.read().split()]
    counts = Counter(numbers)
    return counts.most_common()[:top_n -1: -1]

print(get_most_frequent('numbers.txt', top_n=3))
print(get_least_frequent('numbers.txt', top_n=3))
