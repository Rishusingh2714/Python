# From a file containing numbers separated by comma, print the count of even numbers.
with open("CHAPTER-7/number.txt","r") as f:
    data = f.read()
    print(data)
    
    nums = data.split(",")
    print(nums)
    even_count = 0
    for val in nums:
        if(int(val) % 2 == 0):
            even_count += 1
    print(even_count)
            