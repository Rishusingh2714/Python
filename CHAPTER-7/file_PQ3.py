#SEARCH IF THE WORD word EXISTS IN THE FILE OR NOT.
word = "learning"
with open("CHAPTER-7/practice.txt","r") as f:
    data = f.read()
    print(data.find(word)) #yeh tumhara location bta dega ki kis index pr h wh word
    if(data.find(word)== -1):
        print("NOT FOUND")
    else:
        print("FOUND")
    
#In function:
def check_for_word(word):
    #word = "learning"
    with open("CHAPTER-7/practice.txt","r") as f:
        data = f.read()
        print(data.find(word)) #yeh tumhara location bta dega ki kis index pr h wh word
        if(data.find(word)== -1):
            print("NOT FOUND")
        else:
            print("FOUND")
check_for_word("learning")