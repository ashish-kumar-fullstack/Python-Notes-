# Method overloading means using the same method name with different parameter lists.


# In Other languages, method overloading is supported natively
"""class cal:
    def add(self,a,b):
        print(a+b)
    
    def add(self,a,b,c):
        print(a+b+c)
        


a = cal()
b = cal()
a.add(10,20)
a.add(10,20,30)
"""
# Python does not support traditional compile-time method overloading. However, default arguments can achieve similar behavior.

class Calculator:

    def add(self, a, b, c=0):
        return a + b + c

obj = Calculator()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))
