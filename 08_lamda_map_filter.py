#  Lambda Function
square = lambda x: x ** 2
print(square(5))  # Output: 25

#  Map Function
numbers = [1, 2, 3, 4, 5]
numbers_squared = list(map(lambda x: x ** 2, numbers))
print(numbers_squared)  # Output: [1, 4, 9, 16, 25]


#  Filter Function
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]

