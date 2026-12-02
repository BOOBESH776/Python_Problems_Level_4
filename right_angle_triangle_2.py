n = 8
a = ""
b = ""
for i in range(n,0,-1):
    for j in range(i):
        a = a + "* "
    print(b+a)
    b +="  "
    a = ""