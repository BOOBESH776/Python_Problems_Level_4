# This is a staircase of size : n = 4

   #
  ##
 ###
####

def staircase(n):
    # Write your code here
    a = ""
    for i in range(1,n+1):
        for j in range(n-i):
            a = a + " "
        for x in range(i):
            a = a + "#"
        print(a)
        a = ""
staircase(4)