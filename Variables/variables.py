x = 6
y = "Bibek"
print(x)
print(y)


x, y, z = "BMW", "Mercedes", "Ferrari"
print(x)
print(y)
print(z)

a = b = c = "RedBull"
print(a)
print(b)
print(c)

cars = ["Mercedes", "Ferrari", "Ford"]
x, y, z = cars
print(x)
print(y)
print(z)

x = "I"
y = "am"
z = "learning"
print(x, y, z)

x = "I"
y = "am"
z = "learning"
print(x + y + z)

''' It gives the error, we can't concatenate integer and strings in python.
x = 5
y = "Ram"
print(x + y)
'''

x = 5
y = "Ram"
print(x, y)


x = "beautiful"

def myfunc():
  x = "cute"
  print("She is " + x)

myfunc()

print("She is " + x)

def myfunct():
  global m
  m = "disciplined"

myfunct()

print("She is ", m)


x = "beautiful"

def myfunc():
  global x 
  x = "cute"
  

myfunc()
print("She is " + x)