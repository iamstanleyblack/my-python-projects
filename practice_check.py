SECRET = [114, 115, 115, 120]

def check(pw):
    step1 = [ord(c) for c in pw]
    step2 = [n + 4 for n in step1]
    step3 = step2[:: -1]
    return step3 == SECRET
