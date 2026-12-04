# Numerical data types (INT , FLOAT)--------------------------------
a = 10 
print(type(a))
print(a)
b = 10.5
print(type(b))  
print(b)


# Arithmetic operations (+,-,*,/,**,//,%)---------------------------------

print(100+200)
print(100-50)
print(100*5)
print(100/5)
print(2**5)
print(15//7)
print(22%7) # return remainder



# String data types (STR)---------------------------------

name = "Rudra" 
print(type(name))
print(name)

# sentences
introduction = "My name is Rudra. I am a Python programmer."
print(type(introduction))
print(introduction)



# Boolean data types (BOOL)---------------------------------
is_student = True
is_teacher = False
print(type(is_student))
print(is_student)

# Boolean Expressions (True, False) and Comparison Operators---------------------------------
print(10>5)
print(10<5)
print(10==5)
print(10!=5)
print(10<10)
print(10>10)

# Boolean operations (AND, OR, NOT)---------------------------------

print(is_student and is_teacher)
print(is_student or is_teacher)
print(not is_student)


# casting data types (INT, FLOAT, STR)---------------------------------

# Integer to Float
x_int = 10
y_float = float(x_int)
print(type(y_float))
print(y_float)


# Float to Integer
x_float = 20.5
y_int = int(x_float)
print(type(y_int))
print(y_int)


# Integer to String
a_int = 30
b_str = str(a_int)
print(type(b_str))
print(b_str)


# String to Integer (if string represents a number)
a_str = "40"    
b_int = int(a_str)
print(type(b_int))
print(b_int)


#Note : If the string does not represent a valid number, it will raise a ValueError. For example:

name_str = "hello"
name_int = int(name_str)  # This will raise a ValueError
print(type(name_int))





