'''cities = ["kathmandu","pokhara","chitwan"]
capitalized_cities = []
for city in cities:
    capitalized_cities.append(city.title())
print(capitalized_cities)'''


cities = ["kathmandu","pokhara","chitwan"]
capitalized_cities = [city.title() for city in cities]
print(capitalized_cities)

x = [1,2,3,4]
squares = [x**2 if x%2 ==0 else x +3 for x in x ]
print(squares)

#Use a list comprehension to create a new list first_names containing just the first names in names in lowercase.

names = ["Rick Sanchez", "Morty Smith", "Summer Smith", "Jerry Smith", "Beth Smith"]

first_names = [name.split()[0].lower() for name in names]
print(first_names)


multiples_3= [3 * n for n in range(1,21)]
print(multiples_3)

#List of passed students
scores = {
             "Rick Sanchez": 70,
             "Morty Smith": 35,
             "Summer Smith": 82,
             "Jerry Smith": 23,
             "Beth Smith": 98
          }

passed = [name  for name,marks in scores.items() if marks >= 65]
print(passed)


