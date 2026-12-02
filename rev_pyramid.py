n = 4
a = ""
for i in range(n,0,-1):
    c = n - i
    for x in range(c):
        a = a + " "
    for j in range(i):
        a = a + "* "
    print(a)
    a=""
