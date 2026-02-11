num=int(input("Enter the number:"))
c=0;
while num>0:
    d=num%10
    num=num//10
    c=c+1
    
print("number of Digits:",c)
