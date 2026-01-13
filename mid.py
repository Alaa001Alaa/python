degree={
    '6':2000,
    '7':2500,
    '8':3000,
    '9':3500,
    '10':4000,
    '11':4500
}
employ={}
def add():
    m=[]
    k=input("enter employ number:")
    x=input("enter employ name:")
    m+=[x]
    x=input("enter date:")
    m+=[x]
    x=input("enter degree:")
    m+=[x]
    x=input("enter dayes:")
    m+=[x]
    employ[k]=m

def sum1(k):
    x=int(employ[k][3])
    return x*7
def sum2(k):
    x=degree[employ[k][2]]
    return x-sum1(k)
def printt():
    k=input("enter employ number:")
    print("name: ",employ[k][0])
    print("degree: ",employ[k][2])
    print("salary: ",sum2(k))


op=1
while op!=0:
    op=int(input("1-add || 2-update || 3-print || 0-exit ||enter op:"))
    if op==1:
        add()
    elif op==2:
        add()
    elif op==3:
        printt()
    print("--------------------------------------------")


