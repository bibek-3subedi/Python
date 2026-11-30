# '''What is a Module?
# Consider a module to be the same as a code library.

# A file containing a set of functions you want to include in your application.'''

# #Use a module
# import mymodule
# mymodule.greeting("Bibek")

# a = mymodule.person1["age"]
# print(a)


'''Re-naming a Module
You can create an alias when you import a module, by using the as keyword'''

import mymodule as mx

a = mx.person1["age"]
print(a)

