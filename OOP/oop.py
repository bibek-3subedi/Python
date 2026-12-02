# #Object Oriented Programming



# class Student:
#     college_name = "ABC College"
#     name = "Anonymous" #class attributes 
#     #Default Constructors
#     def __init__(self):
#         pass
#     #Parameterized Constructors
#     def __init__(self,name,marks): #we can write anything instead of self 
#         self.name = name
#         self.marks = marks
#         print("adding new student in Database")
#     def hello(self):
#         print("welcome students",self.name)

#     def get_marks(self):
#         print("the marks is",self.marks)
   

# s1 = Student("Karan",98)
# print(s1.name,s1.marks)

# s2 = Student("Arjun",99)
# print(s2.name,s1.marks)

# print(s2.college_name)

# print(Student.college_name) # object attributes has higher precedence/priority

# s1.hello()
# s1.get_marks()

#Practice 
#Creating student class that takes name and marks of 3 subjects as arguments in constructor.
#Then creating a method to print the average.

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     @staticmethod
#     def hello():
#         print("hello")

#     def display(self):
#         print("the name is",self.name)
#         print("The marks are:",self.marks)

#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum += val
#         avg = sum/len(self.marks)
#         print("The average is ", avg)



# s1 = Student("Bibek",[100,100,100])
# s1.display()
# s1.get_avg()
# s1.hello()

# s1.name= "ADA"
# s1.display()
# s1.get_avg()


# #Abstraction

# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False
#     def start(self):
#         self.acc = True
#         self.clutch =True
#         print("Car started ..")

# car1 = Car()
# car1.start()



# #Encapsulation

# #Wrapping data and functions into a single unit(object)

# #Practice

# class Account:
#     def __init__(self,balance,account_no):
#         self.bal = balance
#         self.acc = account_no

#     def debit(self,value):
#         self.bal -= value
#         print("The current balance after debit  is ",self.get_balance())

#     def credit(self,amount):
#         self.bal += amount
#         print("The current balance after credit is ",self.get_balance())

#     def get_balance(self):
#         return self.bal
# ac1 = Account(10000,1111)
# ac1.debit(4000)
# ac1.credit(5000)


#del keyword

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# s1 = Student("Bibek",20)

# del s1.name
# print(s1.name)
# del s1
# print(s1)

# s2 = Student("Ada",20)
# print(s2)

#Private (like) attributes methods

# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass

#     def reset_pass(self):
#         print(self.__acc_pass)

# acc1 = Account("12345","abcde")

# print(acc1.acc_no)
# print(acc1.reset_pass())


# class Person:
#     __name = "Anonymous"

#     def __hello(self,__name):
#         print("Hello person!",__name)

#     def welcome(self):
#         self.__hello("Bibek")

# p1 = Person()
# p1.welcome()

#for making private : __ underscores ahead can be in variable and methods 


#Inheritance
#When one class derives the properties and methods of another class.


#Single inheritance
# class Car:
#     color = "Black"
#     @staticmethod
#     def start():
#         print("Car started")

#     @staticmethod
#     def stop():
#         print("car stopped")

# class Toyota(Car):
#     def __init__(self,name):
#         self.name = name

# car1 = Toyota("Fortuner")
# car2 = Toyota("Cruiser")

# print(car1.start())
# print(car2.color)


#Multi-level Inheritance
# class Car:
    
#     @staticmethod
#     def start():
#         print("Car started")

#     @staticmethod
#     def stop():
#         print("car stopped")

# class Toyota(Car):
#     def __init__(self,brand):
#         self.brand = brand

# class Fortuner(Toyota):
#     def __init__(self,type):
#         self.type = type


# car1 = Fortuner("Diesel")
# car1.start()


#Multiple Inheritance

# class A:
#     var1 = "This is A"

# class B:
#     var2 = "This is B"

# class C(A,B):
#     var3 = "This is C"
#     def print(self):
#         print(self.var1,self.var2,self.var3)

# c1 = C ()
# c1.print()
# print(c1.var2)
# print(c1.var3)
# print(c1.var3)

#Super Keyword

# class Car:
#     def __init__(self,type):
#         self.type = type
#     @staticmethod
#     def start():
#         print("Car started")

#     @staticmethod
#     def stop():
#         print("Car Stopped")

# class Toyota(Car):
#     def __init__(self,name,type):
#         super().__init__(type)
#         self.name = name
#         super().start()
        


# car1 = Toyota("Prius","Electrical")
# print(car1.type)



#Class Method 
# A class methos is bound to the class and receives the class as an implicit first argument.
#Note: static method can't access or modify class state and generally for utility.

# class Person:
#     name = "Anonymous"

#     # def changeName(self,name):
#         # self.__class__name = "Pappu"
#         # Person.name = name

#     @classmethod
#     def changeName(cls,name):
#         cls.name = name

# p1 = Person()
# p1.changeName("Pappu Kumar")
# print(p1.name)
# print(Person.name)


#Three types of methods
#1.Static Methods ( No attributes)
#2.Class Methods (cls ) cls as attributes
#3. Instance Methods (self )self as attributes

#Property Decorator

# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
        
#     # def calcPercentage(self):
#     #     self.percentage =str((self.phy + self.chem + self.math)/3) + "%"

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math)/3) + "%"
    
# stu1 = Student(98,97,99)
# print(stu1.percentage)

# stu1.phy = 90
# # print(stu1.phy)
# # stu1.calcPercentage()
# print(stu1.percentage)




#Polymorphism: Operator Overloading
#When the same operator is allowed to have different meaning according to the context.


#Implicit Overload
# print(1 + 2) #Addition
# print(type(1))

# print("Bibek" + " Subedi") #Concatenate
# print(type("Bibek"))

# print([1,2,3] + [4,5,6]) #Merge
# print(type([1,2,3]))

# class Complex:
#     def __init__(self,real,img):
#         self.real = real
#         self.img = img

#     def showNumber(self):
#         print(self.real,"i + ",self.img,"j")

#     # def add(self,num2):
#     #     newReal = self.real + num2.real
#     #     newImg = self.img + num2.img
#     #     return Complex(newReal,newImg)

    
#     def __add__(self,num2): #dunder function __add__
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Complex(newReal,newImg)

#     def __sub__(self,num2):
#         newReal = self.real - num2.real
#         newImg = self.img - num2.img
#         return Complex(newReal,newImg)
        
# num1 = Complex(2,3)
# num1.showNumber()

# num2 = Complex(4,6)
# num2.showNumber()

# # num3 = num1.add(num2)
# # num3.showNumber()
# num3 = num1 + num2
# num3.showNumber()

# num4 = num1 - num2
# num4.showNumber()

#Practice Questions

# class Circle:
#     def __init__(self,rad):
#         self.rad = rad

#     def Area(self):
#         print("The area of circle is",(22/7) *self.rad ** 2)
#     def Perimeter(self):
#         print("The perimeter is", 2 * (22/7) * self.rad)
# c1 = Circle(7)
# c1.Area()
# c1.Perimeter()

# class Employee:
#     def __init__(self,role,department,salary):
#         self.role = role
#         self.department = department
#         self.salary = salary

#     def showDetails(self):
#         print("The role is",self.role + ". The department is ",self.department + ".  The salary is ", self.salary)

# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer","IT","3000000")
        
# E1 = Engineer("Bibek","20")
# E1.showDetails()


##Create a class called Order which stores item and its price.
##Use Dunder funvtion __gt__() to convey that :
##order1  > order2 if price of order1 > price of order2

# class Order:
#     def __init__(self,item,price):
#         self.item = item
#         self.price = price
#     def __gt__(self,o2):
#         return self.price > o2.price

# o1 = Order("Calculator1",1600)
# o2 = Order("Calculator2",2400)
# print(o1 > o2) #False


#init method practice
'''Instructions
Inside the editor, complete the following steps:
Create a class called Dog
Add an __init__ method with parameters name and age, and store them as properties using self
Add a method called bark that prints the dog's name followed by " says Woof!"
Create an object d1 of the Dog class with name "Buddy" and age 3
Call the bark method on d1'''

class Dog:
	def __init__(self,name,age):
		self.name = name
		self.age = age
	def bark(self):
		print(self.name ,"says Woof!")

d1 = Dog("Buddy",3)
d1.bark()

#__str__() must return a string. 
#__str__ method (magic method) dunder method
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

p1 = Person("Tobias", 25)
print(p1)

#__str__() must return a string. 

