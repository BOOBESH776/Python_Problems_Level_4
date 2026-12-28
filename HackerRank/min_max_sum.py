# Given five positive integers, find the minimum and maximum values 
# that can be calculated by summing exactly four of the five integers. 
# Then print the respective minimum and maximum values as a single line
# of two space-separated long integers.

# Example : 
# arr = [1,3,5,7,9]
# The minimum sum is 1+3+5+7 = 16 and the maximum sum is 3 + 5 + 7 + 9 = 24. The function prints
# o/p
#16 24

def miniMaxSum(arr):
    # Write your code here
    min_val = arr[0]
    max_val = arr[0]
    sum = 0
    min_max_sum = ""

    for i in range(len(arr)):
        sum+=arr[i]
        if min_val > arr[i]:
            min_val = arr[i]
        elif max_val < arr[i]:
            max_val = arr[i]
    a = sum - min_val
    b = sum - max_val

    min_max_sum = str(b) + " " + str(a)
    print(min_max_sum)
miniMaxSum([1,3,5,7,9])
