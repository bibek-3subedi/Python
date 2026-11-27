how_many_snakes = 1
snake_string = """
Welcome to Python3!

             ____
            / . .\\
            \  ---<
             \  /
   __________/ /
-=:___________/

<3, Juno
"""


print(snake_string * how_many_snakes)


name = str(input("Enter your name:"))
print("Hi {}, Welcome to the Team".format(name))


for i in range(1,10):
    names = str(input("Enter your name: "))
    assignments =int(input("How many assignments are left? "))
    grades =str(input("What's the grade?"))

    print(f"Hi,{names} Assignments left:{assignments}  Grades:{grades}")