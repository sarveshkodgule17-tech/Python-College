m=int(input(" marks in maths:"))
p=int(input(" marks in python:"))
w=int(input(" marks in Web dev:"))
o=int(input(" marks in OS:"))
d=int(input(" marks in DBMS:"))
marks=(m+p+w+o+d)/5
print("The percentage is ",marks)
if marks>=90:
    print("grade A")
elif 90>marks>=80:
    print("grade B")
elif 80>marks>70:
    print("grade c")
elif 70>marks>60:
    print("grade d")
elif 60>marks>=50:
    print("pASS ")
else :
    print("FAIL")
    
