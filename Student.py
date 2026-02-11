class Student:
    def __init__(self, id, name):  
        self.id = id
        self.name = name

    def display(self):
        print(self.id, self.name)

s1 = Student(2310025, "Sarvesh")
s2=  Student(2310027,"Rohan")
s1.display()
s2.display()
