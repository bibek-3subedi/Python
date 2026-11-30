# Array
# Python does not have built-in support for Arrays, but Python Lists can be used instead.

#Arrays are used to store multiple values in one single variable

cars = ["Ford","Volvo","Mercedes","BMW"]

#Access the elements of an Array

x = cars[0]
print(x)

cars[0] = "Toyota"
print(cars)

print(len(cars))

for x in cars:
    print(x)

cars.append("Honda")
print(cars)

#delete the second elements of the cars array
cars.pop(1)
print(cars)

cars.remove("Mercedes")
print(cars)


#Note: Python does not have built-in support for Arrays, 
# but Python Lists can be used instead.