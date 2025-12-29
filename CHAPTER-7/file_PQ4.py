def check_for_line(word):
    #word = "learning"
    with open("CHAPTER-7/practice.txt","r") as f:
        data = True
        line_no = 1
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1
    return -1
print(check_for_line("learning"))