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

print(place)

# place.add([1,2,34,4])
# print(place)
#UNHASHABLE VALUE : Those value which are change due to assigning of different hashing value EX: list, dictionary, set, etc.

#if we want to remove any element
#set.remove(el)
place.remove(7)
print(place)


#if we want to empty the set "set.clear()"
print(len(place))
place.clear()
print(len(place))

#if we want to remove random value in the set "set.pop()"
hill = {"gf","gbf","ng","gfv","rf","rf","f","bg"}
print(hill.pop())

#if we want to combines both set values & returns new "set.union(set1)"
set1 = {1,1,2,3,4,5}
set2 = {3,2,1,4,5,67,8,8}
print(set1.union(set2))

#if we want to combines common values & returns new "set.intersection(set1)"
print(set1.intersection(set2))