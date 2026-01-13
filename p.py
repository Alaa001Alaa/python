stu={}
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
def view():
    x=input("enter id to view:")

    print("name:",stu[x][0])
    print("mark 1:",stu[x][1])
    print("mark 2:",stu[x][2])
    print("mark 3:",stu[x][3])
    print("sum:",stu[x][4])
    print("ave:",stu[x][5])

def update():
    x=input("enter id to view:")
    stu[x][1]=int(input("enter nv:"))
    stu[x][2]=int(input("enter nv:"))
    stu[x][3]=int(input("enter nv:"))
    stu[x][4]=stu[x][1]+stu[x][2]+stu[x][3]
    stu[x][5]=stu[x][4]/3
def printt():
    x=input("enter id to print:")
    if stu[x][5]>10:
        print("Passed")
    else:
        print("failed")

for i in range (0,2):
    k=input("enter id:")
    v=read()
    stu[k]=v

view()
update()
view()
printt()


