num=int(input("Enter the number:"))
c=0;
r=0;
while num>0:
    d=num%10
    num=num//10
    r=r*10+d
    
print(r)
