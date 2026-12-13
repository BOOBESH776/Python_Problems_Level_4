n = 10
a = ""
b = " "
for i in range(1,n+1):
    for j in range(n-i):
        a = a + b
    for x in range(i):
        if i==n:
            a = a + str(i) + " "
        else:
            a = a + str(i) + "  "
    print(a)
    a = ""

for i in range(n-1,0,-1):
    for j in range(n-i):
        a = a + b
    for x in range(i):
        a = a + str(i) + "  "
    print(a)
    a = ""