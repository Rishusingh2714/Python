nums = (1,4,9,16,25,36,49,64,81,100)
x = int(input("Enter any number : "))
i = 0
while i < len(nums) :
    if(x == nums[i]) :
        print("Element found in the tuple at index :",i)
        break
    else:
        print("finding")
    i += 1
