num=int(input("Enter the number:"))
c=0
result=0
n=num
while num>0:
    rem=num%10
    result=result+(rem**3)
    num=num//10
  
    
if n==result:
    print("given number is armstrong")
else:
    print("Not arnmstrong")
