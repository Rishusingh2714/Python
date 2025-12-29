#FILE I/O in Python:- Python can be used to perform operations on a file.(read & write data)

#Types of all files 
# 1.Text Files: .txt, .docx, .log etc.
# 2. Binary Files: .mp4, .mov, .png, .jpeg etc.

# OPERATIONS
# OPEN, READ & CLOSE FILE:- We have to open a file before reading or writing.
# f = open("file_name","mode")
# data = f.read() or f.close()
# mode- r: open for reading (default)
# w: open for writing,truncating the file first
# x: create a new file and open it for writing
# a: open for writing,appending to the end of the file if it exists
# b: binary mode
# t: text mode(default)
# +: open a desk file for updating(reading and writing)
# r+: (READ+OVERWRITE (POINTER AT THE START)-NO TRUNCATE) open for reading and writing.The stream is positioned at the beginning of the file.
# w+: (READ+OVERWRITE-TRUNCATE)open for reading and writing.The file is created if it does not exist,otherwise it is truncated.The stream is positioned at the beginning of the file.
# a+: (READ+APPEND (POINTER AT THE END)-NO TRUNCATE)open for reading and writing.The file is created if it does not exist.The stream is positioned at the end of the file.Subsequent writes to the file will always end up at the then current end of file, irrespective of any intervening fseek(3) or similar.

# agar file same folder me rhega to normal file ka naam likhna rhega aur agar same folder me nhi rha to uska pura path likhna rhega file_name me
f = open("CHAPTER-7/demo.txt","r")
data = f.read()
print(data)
print(type(data)) 
f.close()

# Reading a file
f = open("CHAPTER-7/demo.txt","r")
# data = f.read()  #reads entire file
# print(data)

# data = f.read(7)  #reads starting 7 characters including space
# print(data)

line1 = f.readline()  #reads one line at a time and after the last letter of that line it also read "\n" which is present in it but it is hidden due to which it leaves 1 line space after printing the line but at the last it does not leave space.
print(line1)    
line2 = f.readline()
print(line2)
f.close()

# Writing to a file
f = open("CHAPTER-7/sample.txt","w")
f.write("Hello users")
f.close

# with Syntax
with open("CHAPTER-7\sample.txt","r") as f:   # in this we don't need to close the file because it automatically close it.
    data = f.read()
    print(data)
with open("CHAPTER-7\sample.txt","a") as f: # as : alias {eg- mango : king of fruits} 
    f.write("hello everyone")

# Deleting a file-
# using the os module 
# Module (like a code library) is a file written by another programmer that generally has a functions we can use.

# import os
# os.remove(filename)

import os 
os.remove("CHAPTER-7\sample.txt")