def perfect(n):
    res=0
    for i in range (1,n):
        if num%i==0:
            res=res+i
    return res
n=int(input("enter the number"))
r=perfect(n)
if r==n:
    print("number is perfect")
else:
    print("number is not perfect")
