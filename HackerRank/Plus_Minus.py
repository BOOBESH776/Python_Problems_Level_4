# Given an array of integers, calculate the ratios of its elements that are 
# positive,negative , and zero. Print the decimal value of each fraction on a new line 
# with 6 places after the decimal.

def plusMinus(arr):
    # Write your code here
    p = 0
    n = 0
    z = 0
    for i in range(len(arr)):
        if arr[i] == 0:
            z +=1
        elif arr[i] < 0:
            n += 1
        elif arr[i] > 0:
            p += 1
        
    print(p/len(arr))
    print(n/len(arr))
    print(z/len(arr))
    
plusMinus([-4, 3, -9, 0, 4, 1])

# 0.500000
# 0.333333
# 0.166667

# Explanation

# There are 3 positive numbers, 2 negative numbers, and 1 zero in the array.
# The proportions of occurrence are positive: 

# 3/6=0.500000
# 2/6=0.333333
# 1/6=0.166667