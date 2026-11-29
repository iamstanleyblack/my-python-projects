SECRET = [114, 115, 115, 120]
undo3 = SECRET[::-1]
undo2 = [n - 4 for n in undo3]
print("".join(chr(n) for n in undo2))


