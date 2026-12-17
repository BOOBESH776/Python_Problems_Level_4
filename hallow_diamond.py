n = 4
a = ""
b = " "
for i in range(1,n+1):
    if i==1:
        for j in range(n-i):
            a = a + " "
        for x in range(i):
            a = a + "*"
        print(a)
        a = ""
    else:
        for i in range(n-i):
            a = a + " "
        a = a + "*" + b + "*"
        print(a)
        b += "  "
        a = "" 
b = "" 
for i in range(n-1,0,-1):
    if i==1:
        for j in range(n-i):
            a = a + " "
        a = a + "*"
        print(a)
        a = ""
    else:
        for j in range(n-i):
            a = a + " "
        for x in range(2*i-3):
            b = b + " "
        a = a + "*" + b + "*"
        print(a)
        a = ""
        b = ""