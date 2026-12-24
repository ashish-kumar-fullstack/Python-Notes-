# one parent class, one child class

class A:
    def show(self):
        print("Class A")

class B(A):
    pass

obj = B()
obj.show()