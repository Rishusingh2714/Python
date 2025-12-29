#Set is the collection of the unordered items. Set is mutable but its element is immutable.
#Each element in the set must be unique & immutable.
#We can't put any list or dictionary in the set b'coz they are mutable
collection = {1,2,2,3,3,4,"hello","world","world"}
print(collection) #ignore the order in which we write and store the repeated elements only once
print(len(collection)) #total number of unique items
print(type(collection))

#Empty set
name = {} #this is not a empty set b'coz this is a syntax of empty dictionary.
print(type(name))

name2 = set() # this is a syntax of empty set.
print(type(name2))

#SET METHODS

#if we want to add a element
#set.add(el)
place = set()
place.add("Bihar")
place.add(7)
place.add(7)
place.add((1,2,3,4,5,6,6))
