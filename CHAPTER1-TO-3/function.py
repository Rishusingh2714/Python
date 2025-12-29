str = "i am a coder"
print(str.endswith("er")) #return true if string ends with substr"er"
print(str.capitalize()) #capitalizes 1st character
print(str.replace("am","Java")) #replaces all occurences of old
print(str.find("I")) #returns 1st index of 1 occurrer and if it is not present in it then it gives -1.
print(str.count("am")) #counts the occurence of substr

# From this way we can't do any change in original str. We only create new string 
str = str.capitalize()
#By this way we can do modification in the original string.
print(str.find("I"))