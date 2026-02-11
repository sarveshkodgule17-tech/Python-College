def fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
        return fact
num=int(input("enter number"))
res=fact(num)
print("factorial:",res)
