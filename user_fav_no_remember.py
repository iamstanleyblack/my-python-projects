import json

filename = 'store.json'

with open(filename) as f_obj:
    colorname = json.load(f_obj)
    print("I know your favorite number! It's " + colorname + ".")