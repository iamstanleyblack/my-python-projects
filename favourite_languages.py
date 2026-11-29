from collections import OrderedDict
#Start by importing the OrderedDict class from the module collections here.

favorite_languages = OrderedDict()
# Create an instance of the OrderedDict class and store this instance in favorite_language
favorite_languages['jen'] = 'python'
favorite_languages['sarah'] = 'c'
favorite_languages['edward'] = 'ruby'
favorite_languages['phil'] = 'python'

for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " + language.title())