a=int(input("Enter the first side of triangle:"))
b=int(input("Enter the second side of triangle:"))
c=int(input("Enter the Third side of triangle:"))
if a==b and b==c :
    print("Equilateral triangle")
elif a==b or b==c or a==c:
    print("isoscales")
else:
    print("scales")
