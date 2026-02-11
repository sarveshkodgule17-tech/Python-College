def max():
    if a>b and a>c:
        print("First number is maximum",a)
    if b>c and b>a:
        print("Second number is maximum",b)
    if  c>a and c>b:
        print("third number is maximum",c)
    a=int(input("Enter the First Number"))
    b=int(input("Enter the Second Number"))
    c=int(input("Enter the Third Number"))
    max()

