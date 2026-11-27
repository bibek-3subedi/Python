#*args and **kwargs allow functions to accept a unknown number of arguments.

#*args
#The *args parameter allows a function to accept any number of positional arguments.
# def greet(greeting,*names):
#     print(f"{greeting} {names}")

# greet("hello","Thor","Dr.Strange","IronMan")


# def my_function(*numbers):
#   total = 0
#   for num in numbers:
#     total += num
#   return total

# print(my_function(1, 2, 3))
# print(my_function(10, 20, 30, 40))
# print(my_function(5))


def maxf(*nums):
   if len(nums)== 0:
      return None
   max_num = nums[0]
   for nums in nums:
    if max_num < nums:
      max_num = nums
   return max_num

print(maxf(2,3,4,5,89))


#Kwargs
#The **kwargs parameter allows a function to accept any number of keyword arguments.

def my_function(**myvar):
  print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function(name = "Bibek", age = 20, city = "Kathmandu")

def order_pizza(size, *toppings, **details):
    print(f"Size: {size}")
    print(f"Toppings: {toppings}")
    print(f"Extra details: {details}")

order_pizza("Large", "cheese","chicken", spicy=True,sweet = True, delivery="home")


#Unpacking Lists with *
def my_function(a, b, c):
  return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers) 
print(result)

def my_function(fname, lname):
  print("Hello", fname, lname)

person = {"fname": "Odin", "lname": "Thor"}
my_function(**person)

