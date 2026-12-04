n = 8
a =""
b = " "
for i in range(n,0,-1):
    for j in range(n-i):
        a = a + b
    for x in range(i):
        a = a + "* "
    print(a)
    a = ""