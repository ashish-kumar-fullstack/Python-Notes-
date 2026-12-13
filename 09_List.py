# initialize a list
list1 = [1, 2, 3, 4, 5]




# Accessing elements
print(list1[0])  # First element
print(list1[-1])  # Last element
print(list1[2:4])  # Slicing
print(list1[::2])  # Every second element
print(list1[::-1])  # Reversing the list
print(len(list1))  # Length of the list
print(list1.count(3))  # Count occurrences of 3
print(list1.index(3))  # Find the index of 3
print(3 in list1)  # Check if 3 is in the list
print(4 not in list1)  # Check if 4 is not in the list
print(list1 + [6, 7, 8])  # Concatenation
print(list1 * 2)  # Repetition



# nested list
nested_list = [[1, 2], [3, 4], [5, 6]]
print(nested_list)
print(nested_list[0][0])  # Accessing the first element of the first nested list
print(nested_list[1][1])  # Accessing the second element of the second nested list

for i in range(len(nested_list)):
    for j in range(len(nested_list[i])):
        print(nested_list[i][j], end=' ')
    print()  # for new line after each nested list
    


students = ["Ashish", "Rahul", "Priya", "Anjali"]

students.append("Rohit")  # Adding an element to the end of the list
print(students)  # Printing the updated list

students.pop() # Removing the last element from the list
print(students)  # Printing the updated list
    
students.insert(2, "Shivam")  # Inserting an element at a specific index
print(students)  # Printing the updated list
    
students.remove("Priya")  # Removing a specific element
print(students)  # Printing the updated list


students.clear()  # Clearing the list
print(students)  # Printing the updated list

