# Functions
# Defining a function
def my_name():
    print("My name is ashish.")
    
# Calling the function
my_name()

# parameters and arguments
def greet(name):  # parameter
    print(f"Hello, {name}!")
    
greet("Alice")  # argument
greet("Bob")


#  function arguments

def greate (name, age):  # parameters
    print(f"Hello, {name}! You are {age} years old.")
greate("Alice", 30)  # arguments

# default values
def greet_default(name, age=25):  # default value for age
    print(f"Hello, {name}! You are {age} years old.")

greet_default("Alice")  # uses default age
greet_default("Bob", 30)  # overrides default age

# *args 
def greet_people(*names):  # *args for variable number of arguments
    for name in names:
        print(f"Hello, {name}!")
        
greet_people("Alice", "Bob", "Charlie")


# kwargs

def greet_with_age(**kwargs):  # **kwargs for variable keyword arguments
    for key, value in kwargs.items():
        print(f"{key}: {value}")

greet_with_age(Alice=30, Bob=25, Charlie=35)
