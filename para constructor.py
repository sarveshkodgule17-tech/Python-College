class Student:
    def __init__(self,name,age,prn):
        self.name = name
        self.age= age
        self.prn = prn

    def display(self):
        print(self.name,self.age,self.prn)

sarvesh=Student("Sarvesh",19,2310025)
sarvesh.display()
rohan=Student("Rohan",19,2310027)
rohan.display()
    
