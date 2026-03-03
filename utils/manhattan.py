def manhattan(v1,v2):
    dis = 0
    for i in range(len(v1)):
        x=v1[i]
        y=v2[i]
        dis = dis + abs(x-y)
    print(dis)

