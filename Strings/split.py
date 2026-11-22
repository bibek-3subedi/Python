#split methods:
str = " The lion lives in the jungle."
print(str.split())

#Here  the separator is space, and the maxsplit argument is set to 3.
print(str.split(' ',3))

#Using '.' or period as a separator.
print(str.split('.',3))

#Using no separators but having a maxsplit argument of 3.
print(str.split(None,3))

