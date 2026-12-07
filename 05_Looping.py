# Looping

# for loop
for i in range(5):
    print(i)
    
# while loop
count = 0  
while count < 5:
    print(count)
    count += 1
    print(count)

# break, continue, pass
for i in range(10):
    if i == 5:
        break  # Exit the loop when i is 5
    print(i)

for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i)

for i in range(10):
    if i == 5:
        pass  # Do nothing when i is 5
    print(i)
    
# rannge ,enumerate and zip function

# range function
for i in range(1, 6):
    print(i)    

# enumerate function
fruits = ['apple', 'banana', 'cherry']
for index, fruit in enumerate(fruits):
    print(f"Index: {index}, Fruit: {fruit}")



# zip function
names = ['Alice', 'Bob', 'Charlie']
scores = [85, 90, 78]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
    



#  Nested loops
for i in range(3):
    for j in range(3):
        print(f"i={i}, j={j}")


    
