def add ():
    stu={};
    k=input("enter id:")
    info=[]
    x=input("enter name:")
    info+=[x]
    info +=[int(input ("enter m1:"))]
    info +=[int(input ("enter m2:"))]
    info +=[int(input ("enter m3:"))]
    sum=info[1]+info[2]+info[3]
    info +=[sum]
    info +=[sum/3]
    stu[k]=info
    return stu[k]
def view(stu):
    print(stu)
view(add())
