n = 4
a = ""
for i in range(n,0,-1):
    for j in range(i):
        a = a + "* "
    print(a)
    a = ""