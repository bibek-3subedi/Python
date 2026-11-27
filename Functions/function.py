#function

def area(length,breadth):
    print("The area is", length * breadth)
area(5,4)

def cylinder_volume(height = 1, radius =1):
    pi = 3.14159
    return height  *pi*  radius ** 2
result = cylinder_volume()
print(result)

print(cylinder_volume(height=10, radius=7))

#default parameter must come after the non  default parameter.
def greet(name,greeting ="hello "):
    print(greeting + name)
greet("Bibek")

def readable_timedelta(days):
    year = days// 365
    remaining_days = days % 365
    months = remaining_days//30
    final_days = remaining_days%30
    days = final_days
    return(f"year:{year}  months:{months} days:{days}")
    
print(readable_timedelta(100))


word = "hello"
def some_function():
    print(word)

some_function()



'''def multiply(x, y):
    return x * y'''

#Lambda expression

multiply = lambda x,y: x*y

print(multiply(4,7))

#Lambda with Map
'''map() is a higher-order built-in function that takes a function and iterable as inputs, and returns an iterator that applies the function to each element of 
the iterable. The code below uses map() to find 
the mean of each list in numbers to create the list averages. Give it a test run to see what happens.

Rewrite this code to be more concise by replacing
 the mean function with a lambda expression
   defined within the call to map().'''

numbers = [
              [34, 63, 88, 71, 29],
              [90, 78, 51, 27, 45],
              [63, 37, 85, 46, 22],
              [51, 22, 34, 11, 18]
           ]

#def mean(num_list):
 #   return sum(num_list) / len(num_list)
    
mean = lambda num_list: sum(num_list)/len(num_list)

averages = list(map(mean, numbers))
print(averages)


# Practice Questions
#Lambda with Filter
'''filter() is a higher-order built-in function that takes a function and iterable as inputs and returns an iterator with the elements from the iterable for which the function returns True. The code below uses filter() to get the names in cities that are fewer than 10 characters long to create the list short_cities. Give it a test run to see what happens.

Rewrite this code to be more concise by replacing the is_short function with a lambda expression defined within the call to filter()'''

cities = ["New York City", "Los Angeles", "Chicago", "Mountain View", "Denver", "Boston"]

short_cities = list(filter(lambda name:  len(name) <10, cities))
print(short_cities)