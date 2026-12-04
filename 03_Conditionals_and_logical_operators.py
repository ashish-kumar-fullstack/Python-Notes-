# Conditionals ==, !=, >, <, >=, <=
print(5 == 5)  # True
print(5 != 3)  # True
print(10 > 5)   # True
print(3 < 7)    # True
print(8 >= 8)  # True
print(2 <= 4)  # True


# logical operators (and, or, not)

print(5 > 3 and 8 < 10)    # True   
print(5 > 3 or 8 < 10)     # True
print(not (5 > 3 and 8 < 10))    # True




# if , elif , else

# if statement

is_cold = False
if is_cold:
    print("It's cold outside. Wear a jacket!")

# if else statement
age = 20

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
    


# if elif else statement
score = 85
if(score >= 90):
    print("A")
elif(score >= 80):
    print("B")
elif(score >= 70):
    print("C")
elif(score >= 60):
    print("D")
else:
    print("F")
    

    
