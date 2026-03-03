from utils import manhattan
from scipy.spatial.distance import cityblock 

if(__name__=="__main__"):
    
    file = open("in.txt","r")
    linie1 = file.readline()
    linie2 = file.readline()

    v1 = [int(x) for x in linie1.split()]
    v2 = [int(x) for x in linie2.split()]

    manhattan.manhattan(v1,v2)
    print(cityblock(v1,v2))

    file.close()