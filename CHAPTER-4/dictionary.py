info = {
    "name" : "gkfd", #key : value
   "age" : 20,
   "Value" : 10000000000000,
   "Price" : 594.30,
   "tup" : (34,55,66,),
   "list" : [54, "Rghihu" ,65.67],
   "place" : True,
   12 : 14,
   12.57 : 65
}
print(info)
print(info["name"]) #this is to access the following value by using key

# To assign any key a new value
info["name"] = "bgjnfd"
print(info)

# To add a new key : value pair in a dictionary
info["subject"] = "Physics"
print(info)

# We can also create a null dictionary in which there is no element presents
null_dict = {}
print(null_dict)

# We can also add element in the null dictionary
null_dict["name"] = "bgvf" 
print(null_dict)

# Nested dictionary
student = {
    "name" : "fhjj",
    "subject" : {
        "Phy" : 98,
        "Chem" : 89,
        "Math" : 79
        },
    "Roll_no" : 45
}
print(student)
# We can access the value by their following key
print(student["subject"])
# We can also access the value of any key which is present in nested dicionary
print(student["subject"]['Phy'])

# Dictionary method-
#if we want to know which keys we use in the code
print(info.keys())
print(len(info.keys())) #to calculate no. of keys used in the dictionary
#Changing into tuple to list or list to tuple or integer to float,etc. is known as TYPECAST
print(list(info.keys())) #to get output in form of list
print(tuple(info.keys())) #to get output in form of tuple
print(student.keys()) #in this method we can't get keys used in nested dictionary


#if we want to know which value we use in the code
print(info.values())
print(student.values())
print(len(student.values()))
print(tuple(info.values()))

#if we want to get key and value both
print(info.items()) #returns all(key,value) pairs as tuple
print(student.items())
pair = list(info.items())
print(pair[0])   #by this way we can now access by their index

#if we want to know which value we use in the code without giving any error 
print(info.get("name"))
#info["name"] also gives the same value then why we use this?
#b'coz if we use info["name"] we get same value as info.get("name")
# but if by mistake we write the code info["name2"] or anything which 
# is not a key of that particular dictionary then in output we get "ERROR"
#  and if error comes in the code then after that rest code is not running
# that's why for running the rest code properly we use info.get("name2")
#  which gives "None" in output. SInce we get None as output our rest code is working properly
print(info.get("name2"))

#if we want to insert the specified items to the dictionary
new_dict = {"ghf" : "htgrf" , 123 :34 , "name" : "gbfdfg"} 
#by help of this we can add new key and valuein it and also we update the value of any key ex: "name"
info.update(new_dict) 
print(info)