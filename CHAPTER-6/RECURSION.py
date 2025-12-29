# Recursion :- When a function calls itself repeatedly.
# Ex:- prints n to 1 backwards 
def show(n):
    if(n == 0):
        return
    print(n)
    show(n-1)

show(10)

def factorial(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n * factorial(n-1)
    
print(factorial(5))