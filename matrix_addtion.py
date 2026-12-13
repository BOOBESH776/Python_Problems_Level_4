a = [[2,3,4],[5,6,7],[8,9,10]]
b = [[11,12,13],[14,15,16],[17,18,19]]
lst = []
for i in range(len(a)):
    emp = []
    for j in range(len(a[i])):
        x = a[i][j] + b[i][j]
        emp.append(x)
    lst.append(emp)
print(lst)