# Tuple
tuple1 = (1, 2, 3, 4, 5)
print(tuple1)


tuple2 = ("apple", "banana", "cherry")
print(tuple2)


tuple3 = (1, "apple", 3.14, True)
print(tuple3)


print(tuple1[0])  # First element
print(tuple2[-1])  # Last element
print(tuple3[1:3])  # Slicing
print(len(tuple1))  # Length of the tuple
print(tuple1[0] in tuple1)  # Check if an element is in the tuple
print(tuple1[0] not in tuple1)  # Check if an element is not in the tuple
print(tuple1 + (6, 7, 8))  # Concatenation
print(tuple1 * 2)  # Repetition
print(tuple1.count(3))  # Count occurrences of 3
print(tuple1.index(3))  # Find the index of 3
print(tuple1[::-1])  # Reversing the tuple



