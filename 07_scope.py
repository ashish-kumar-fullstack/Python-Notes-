var1 = 10
def my_function():
    var2 = 20
    print("Inside the function, var2:", var2)
    print("Inside the function, var1:", var1)

print("Outside the function, var1:", var1)  # Accessible
# print("Outside the function, var2:", var2)  # This will raise an error because var2 is not accessible outside the function

my_function()  # Call the function to see the output