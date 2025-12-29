# f = open("CHAPTER-7/practice.txt","w")
# f.write("Hi everyone" "\n"
# "we are learning File I/O" "\n"
# "using Java" '\n'
# "I like programming Java. ")
with open("CHAPTER-7/practice.txt","w") as f:
    f.write("Hi everyone\n")
with open("CHAPTER-7/practice.txt","a") as f:
    f.write("we are learning File I/O" "\n"
"using Java" '\n'
"I like programming Java. ")
    
