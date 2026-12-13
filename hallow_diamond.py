n = 4
a = ""
b = " "
for i in range(1,n+1):
    for j in range(n-i):
        a = a + " "
    if i==1:
        a = a + " *"
        print(a)
        a = ""
    # elif i==n:
    #     for x in range(i):
    #         a = a + " *"
    #     print(a)
    #     a = ""
    else:
        a = a + " *" + b + "*"
        print(a)
        a = ""
        b+="  "