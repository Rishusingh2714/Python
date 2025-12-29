dict = {}
subject1 = input("Enter the subject name : ")
marks1 = float(input("Enter the marks you get in that subject : "))
# dict[subject1] = marks1
dict.update({subject1 : marks1})
subject2 = input("Enter the subject name : ")
marks2 = float(input("Enter the marks you get in that subject : "))
# dict[subject2] = marks2
dict.update({subject2 : marks2})
subject3 = input("Enter the subject name : ")
marks3 = float(input("Enter the marks you get in that subject : "))
# dict[subject3] = marks3
dict.update({subject3 : marks3})
print(dict)