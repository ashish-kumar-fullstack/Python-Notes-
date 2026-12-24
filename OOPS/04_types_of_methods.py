# 1. Instance Method / used to modify instance variables
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

s1 = Student("Ashish")
s1.display()



# Class Method / used to modify class variables
class Student:

    school = "ABC School"

    @classmethod # Class Method decorator
    def change_school(cls, name):
        cls.school = name

Student.change_school("XYZ School")

print(Student.school)


# Static Method / used as a helper function  / does not receive instance or class implicitly

class MathOperations:

    @staticmethod
    def add(a, b):
        return a + b


print(MathOperations.add(10, 20))
