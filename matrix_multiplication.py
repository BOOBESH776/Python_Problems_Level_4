a = [[1,2,3],[4,5,6]]
b = [[1,4],[2,5],[3,6]]
lst = []
for i in range(len(a)):
    em = []
    for j in range(0,len(b[i])):
        sum = 0
        for x in range(len(b)):
            x = a[i][x] * b[x][j]
            sum+=x
        em.append(sum)
    lst.append(em)
print(lst)