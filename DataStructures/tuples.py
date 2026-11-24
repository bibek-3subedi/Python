thistuple = ("apple", "banana", "cherry")
print(thistuple)


#tuples can also be created without parenthesis.
thistuple = "apple", "banana", "cherry"
print(thistuple)

#tuples allows duplicate values.
thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

AngkorWat = (13.4125, 103.866667)

print(type(AngkorWat))
# <class 'tuple'="">

print("AngkorWat is at latitude: {}".format(AngkorWat[0]))
# AngkorWat is at latitude: 13.4125

print("AngkorWat is at longitude: {}".format(AngkorWat[1]))
# AngkorWat is at longitude: 103.866667

dimensions = 52, 40, 100
length, width, height = dimensions
print("The dimensions are {} x {} x {}".format(length, width, height))

length, width, height = 52, 40, 100
print("The dimensions are {} x {} x {}".format(length, width, height))

#create tuple with one element : at the end comma is needed
thistuple = ("apple",)
print(type(thistuple))

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))

#create empty tuples
thistuple = ()
print(type(thistuple))


# tuple can contain multiple datatypes.
tuple1 = ("abc", 34, True, 40, "male")
