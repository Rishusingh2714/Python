# To map with real world scenarios, we started using objects in code. This is called object oriented programming.

# CLASS & OBJECT IN PYTHON:- Class is a blueprint for creating objects.

#Creating class
class Student:
    name = "Rishu"

#creating object(instance of class)
s1 = Student()
print(s1.name)

# __init__ Function:
# Constructor: All classes have a function called _init_(), which is always executed when the class is being initiated.

#creating class
class Student:
    def __init__(self, name, marks):  #this is parameterized constructor because there are more parameter except "self" in the constructor and if their is only "self" parameter in the constructor then it is known as default constructor.
        self.name = name
        self.marks = marks
        print("This shows that the constructor is automatically call without any calling. ")
    # def __init__(self):  #this is default constructor
    #     pass
#creating object
s1 = Student("Rishu",98)
print(s1.name,s1.marks)
s2 = Student("Shivangi",98)
print(s2.name)


# **" PARAMETER IS A REFERENCE TO THE CURRENT INSTANCE OF THE CLASS, AND IS USED TO ACCESS VARIABLES THAT BELONGS TO THE CLASS.

# CLASS & INSTANCE ATTRIBUTES:
# CLASS Attributes: Jo cheez same hote h saare ke saare objects ke liye hum unhe class attribute bna dete h
# Class.attr
#Aur  jo sbke liye different hota h unhe instance attribute bolenge
#obj.attr
#preference order: obj attr > class attr
class Student:
     college_name = "ABC College"
     name = "ABCD" #both class and object attributes have same name but here obj attr got prefrencre
     def __init__(self, name, marks):  
        self.name = name
        self.marks = marks
       # print("This shows that the constructor is automatically call without any calling. ")
s1 = Student("Rishu",98)
print(s1.name,s1.marks)
print(s1.college_name)
s2 = Student("Shivangi",98)
print(s2.name)

# METHODS:
class Student:
     college_name = "ABC College"
     name = "ABCD" #both class and object attributes have same name but here obj attr got prefrencre
     def __init__(self, name, marks):  
        self.name = name
        self.marks = marks
     def welcome(self):
        print("Welcome",self.name)
     def get_marks(self):
         return self.marks
     
s1 = Student("Rishu",98)
s1.welcome()
print(s1.get_marks())

# STATIC METHODS: Methods that don't use the self parameter (work at class level)

class Student:
    @staticmethod  #decorator
    def college():  #isme humko self nhi likhna pdega 
        print("ABC College")

#  * Decorators allow us to wrap another function in order to extend the behaviour of the wrapped function, without permanently modifying it.
#IMPORTANT:
# -> Abstraction: Hiding the implementation details of a class and only showing the essential features to the user.
class Car:
    def __init__(self):
        self.accelerate = False
        self.Break = False
        self.clutch = False
    def start(self):
        self.clutch = True
        self.accelerate = True
        print("Car started...")
car1 = Car()
car1.start()


    
# ->Encapsulation: Wrapping data and functions into a single unit(object).
