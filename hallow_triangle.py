n  = int(input("Enter : "))
a = ""
b = " "
c = " "
for i in range(1,n+1):
    if i==1 or i==n:
        for j in range(n-i):
            a = a + b
        for x in range(i):
            a = a + " *"
        print(a)
        a = ""
    else:
        for j in range(n-i):
            a = a + b
        a = a + " *" + c + "*"
        print(a)
        a = ""
        c = c + "  "