# __init__()
class Student:

    def __init__(self, name, age): # intit is a constructor 
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Ashish", 22)
s2 = Student("Rahul", 23)

s1.display()
s2.display()