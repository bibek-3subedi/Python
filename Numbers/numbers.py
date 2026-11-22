# three numeric types in python
''' int 
    float
    complex'''

a = 1
b = 1.5
c = 1j

print(type(a))
print(type(b))
print(type(c))

# type conversion 

a = float(a)

b = int(b)

c = complex(a)
print(type(a))
print(type(b))
print(type(c))


#Random Number

import random
print(random.randrange(1,10))