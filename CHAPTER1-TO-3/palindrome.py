list1 = ['1','2','3','2','1']
list3 = list1.copy()
list1.reverse()

if (list1 == list3):
    print(list1, " is palindrome")
else:
    print(list1, "is not palindrome")