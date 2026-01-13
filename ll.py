def add():
    stu={}
    k=input("enter id:")
    info=[]
    x=input("enter name:")
    info =+[x]
    ##info =+[int(input ("enter m1:"))]
   ## info =+[int(input ("enter m2:"))]
    ##info =+[int(input ("enter m3:"))]
    ##sum=info[1]+info[2]+info[3]
    ##info =+[sum]
    ##info =+[sum/3]
    ##stu[k]=info
    return stu[k]
def read():
    stu={}
    k=input("id:")
    s=[]
    x=input("enter name:")
    s+=[x]
    x=int(input("enter mark 1:"))
    s+=[x]
    x=int(input("enter mark 2:"))
    s+=[x]
    x=int(input("enter mark 3:"))
    s+=[x]
    sum=0
    for i in range (1,4):
        sum=sum+s[i]
    s+=[sum]
    ave=sum/3
    s+=[ave]
    stu[k]=s
    return stu[k]
