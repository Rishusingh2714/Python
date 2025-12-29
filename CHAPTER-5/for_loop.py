#Loops are used for sequential traversing list,string,tuples,etc.
# list = [1,2,3,4]
# for el in list :
#     print(el)
list = [1,2,3,4,5,6,7]
for val in list: #we can give any name to element ex;-el,val,val,dal,etc.
    print(val)

#for loop with else
string = "apna college"
for val in string:
    print(val)
else:
    print("End")


#range() :- Range functions returns a sequence of numbers,starting from 0 by 
# default,and increments by 1(by default), and stops before a specified number.
#range(start?,stop,step)  Ex:-
for el in range(5):       #step and start is optional.It depends on us that we give it or not.
    print(el)             # b'coz we know that it automatically start from 0 and increase by 1 so its step = 1 & start = 0.

for el in range(1,5):
    print(el)

for el in range(1,5,2):
    print(el)



# pass Statement: pass is a null statement that does nothing.It is used as a placeholder for future code.
#for el in range(10)
#    pass