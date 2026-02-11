def nsum():
    n=int(input("Number you want to add :"))
    count=1
    s=0
    while count<=n:
        num=int(input("Enter number :"))
        s=s+num
        count=count+1
    return s


total=nsum()
print("Sum of all these numbers is ",total)
