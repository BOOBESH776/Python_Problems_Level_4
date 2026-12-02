n = 4
a = ""
for i in range(1,n+1):
    c = n-i
    for j in range(c):
        a = a + " "
    for x in range(i):
        a = a + "* "
    print(a)
    a = ""