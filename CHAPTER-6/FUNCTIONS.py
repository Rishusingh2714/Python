# FUNCTIONS : Block of statements that perform a specific task.
# def func_name(parameter1,parameter2):
    #some work it do
    #retun val
# for calling it we use:
# func_name(argument1,argument2)
# Ex:-
def sum(a,b): # this is function definition where a & b are the parameters
    sum = a + b
    return sum
sum1 = sum(1,4444444) #function call; and 1 & 4444444 are the arguments
print(sum1)
print(sum(5,7)) 
print(sum(9,10))
  
def multiply(a,b):
    return a*b
print(multiply(7,6))

# without the parameters 
def print_hello():
    print("hello world") # this function does not need any input and also does not give any output means return value

print_hello()
print_hello()
print_hello()
#in this type of function if we call this function in the print statement then it gives "None" in output b'coz it does n't give any output

#average of 3 numbers
def avg(a,b,c):
    avg = (a+b+c)/3
    return avg
print (avg(1,2,3))

# TYPES OF FUNCTIONS IN PYTHON
# -> Built-in Functions- print(),len(),type(),range()
# -> User defined Functions- which is written by users

# DEFAULT PARAMETERS:- Assigning a default value to parameter, which is used when no argument is passed.
def sum(a = 2, b=5):
    sum = a + b
    return sum
print(sum())
#if we want to give only one argument then
def sum(a,b=2):      # we can't give any value to "a" b'coz according to the rule, first non default parameter comes and then default parameter comes.
    sum = a + b
    return sum
print(sum(9))

