def fact(n):
    fact = 1
    i = 1
    while i<=n:
        fact = fact*i
        i += 1
    print(fact)
        
    return fact
#print(fact(6))
fact(10)