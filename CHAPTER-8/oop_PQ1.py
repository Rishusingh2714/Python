#create student class that takes name &marks of 3 subjects as arguments in constructor.Then create a method to print the average.

class Student:
    def __init__(self,name,marks1,marks2,marks3):
        self.name = name
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
    def avg(self):
        avg = (self.marks1 + self.marks2 + self.marks3)/3
        print(avg)
name = input("Enter your name :")
marks1 = int(input("Enter your marks1: "))
marks2 = int(input("Enter your marks2: "))
marks3 = int(input("Enter your marks3: "))
s1 = Student(name,marks1,marks2,marks3)
s1.avg()