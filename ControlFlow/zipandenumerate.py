letters = ["a","b","c"]
numbers = [1,2,3]

for letter,num in zip(letters,numbers):
    print(f"{letter}:{num}")

for index,letter in enumerate(letters):
    print(f"{letter} index : {index}")

#Unzip the cast tuple into two names and heights tuples.
cast = (("Barney", 72), ("Robin", 68), ("Ted", 72), ("Lily", 66), ("Marshall", 76))

names,heights = zip(*cast)

print(names)
print(heights)


#Practice QUestions
#Use zip to write a for loop that creates a string specifying the label and coordinates of each point and appends it to the list points. 
# Each string should be formatted as label: x, y, z. For example, the string for the first coordinate should be F: 23, 677, 4.

x_coord = [23, 53, 2, -12, 95, 103, 14, -5]
y_coord = [677, 233, 405, 433, 905, 376, 432, 445]
z_coord = [4, 16, -6, -42, 3, -6, 23, -1]
labels = ["F", "J", "A", "Q", "Y", "B", "W", "X"]

points = []
# write your for loop here

for x_cord, y_cord, z_cord, label in zip(x_coord, y_coord, z_coord, labels):
    points.append("{}: {}, {}, {}".format(label, x_cord, y_cord, z_cord))


for point in points:
    print(point)


#Use zip to create a dictionary cast that uses names as keys and heights as values.
cast_names = ["Barney", "Robin", "Ted", "Lily", "Marshall"]
cast_heights = [72, 68, 72, 66, 76]

cast = dict(zip(cast_names,cast_heights))
print(cast)

#Unzip the cast tuple into two names and heights tuples.
cast = (("Barney", 72), ("Robin", 68), ("Ted", 72), ("Lily", 66), ("Marshall", 76))

names,heights = zip(*cast)

print(names)
print(heights)


#Use zip to transpose data from a 4-by-3 matrix to a 3-by-4 matrix.
data = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11))

data_transpose = tuple(zip(*data))
print(data_transpose)

#Practice Question
'''Use enumerate to modify the cast list so that each element contains the name followed by the character's corresponding height. 
For example, the first element of cast should change from "Barney Stinson" to "Barney Stinson 72".'''
cast = ["Barney Stinson", "Robin Scherbatsky", "Ted Mosby", "Lily Aldrin", "Marshall Eriksen"]
heights = [72, 68, 72, 66, 76]

for i, character in enumerate(cast):
    cast[i] = character + " " + str(heights[i])

print(cast)

