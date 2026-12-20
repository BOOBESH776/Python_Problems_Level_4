n = 4
a = ""
lst = [1]
for i in range(1,n+1):
    for i in range(len(lst)):
        a = a + str(lst[i]) + " "
    print(a)
    a=""
    em=[1]
    for j in range(len(lst)-1):
        x = lst[j] + lst[j+1]
        em.append(x)
    em.append(1)
    lst = em

    # else:
    #     lst = [1,1]
    #     for i in range(len(lst)):
    #         j = i
    #         j = j + 1
    #         em =[]
    #         if i<len(lst)-1 and j<len(lst):
    #             x = lst[i] + lst[j]
    #             em.append(x)
                
    #     for x in range(len(em)):
    #         a = a + "*" + str(em[x]) + "*"
    #     print(a)