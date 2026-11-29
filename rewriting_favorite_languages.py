from collections import OrderedDict
# call the class OrderedDict from a module called collections in python's standard library

call_dict = OrderedDict()
# calling the OrderedDict class and storing it inside a variable called call_dict

call_dict['blue'] = 'socks'
call_dict['red'] = 'petals'
call_dict['indigo'] = 'vase'
call_dict['brown'] = 'floor'
call_dict['black'] = 'chair'
call_dict['purple'] = 'cardillac'
call_dict['maroon'] = 'jar'
call_dict['white'] = 'sky'

for color, item in call_dict.items():
    print("The color of the " + item.title() + " is " + color.title())
