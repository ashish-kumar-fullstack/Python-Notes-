# exception handling


# print(x)
"""
try:
    print(x)
except NameError:
    print("var is not defined !")"""
    
"""
try:
    n = int(input("Enter a number "))
    result = 100/n
except ZeroDivisionError:
    print("can't divide by zero")
except TypeError:
    print("str can't devide a number ")
except ValueError:
    print("Please Enter a valid number ")
else:
    print("Result : ", result )
finally:
    print("code terminated ")
 """   
    
# raise your own error 


def withdrow(amount):
    balance = 100000
    if amount <= 0:
        raise ValueError("Amount should be positive !")
    if amount > balance:
        raise ValueError("withdrowal amount is greater than your account balance")
    
    print("withdrow successfully !!")
    print("Balance : ", balance - amount)
    

# withdrow(1000000)