def maximum():
    n1=int(input("Enter First No. : "))
    n2=int(input("Enter Second No.: "))
    n3=int(input("Enter Third No. : "))
    if n1>n2 and n1>n3:
       print("First number is maximum ", n1)

    if n2>n1 and n2>n3:
       print("Second number is maximum ", n2)
       
    if n3>n1 and n3>n2:
       print("First number is maximum ", n3)


maximum()
