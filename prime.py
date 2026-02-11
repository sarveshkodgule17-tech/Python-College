def prime(n):
    for i in range(1,n+1):

        if(n%i)==0:
            count=count+i
        return prime

a=int(input("Enter the Number"))
c=prime(a)
if(c<=2):
    print("number is prime")
else:
    print("number is not prime")
    
