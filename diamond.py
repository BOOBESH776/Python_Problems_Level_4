n = 1
a="" 
b = " "
for i in range(1,n+1):
    for j in range(n-i):
        a = a + b
    for x in range(i):
        a = a + "* "
    print(a)
    a=""
for i in range(n-1,0,-1):
    for j in range(n-i):
        a = a + b
    for x in range(i):
        a = a + "* "
    print(a)
    a= ""