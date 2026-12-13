set1 = {1, 2, 3, 4, 5}
print(set1)
print(type(set1))
print(len(set1))
# NOTE : print(set1[0])  # This will raise an error because sets are unordered and do not support indexing

print(3 in set1)  # Check if an element is in the set
print(6 not in set1)  # Check if an element is not in the set
print(set1.union({6, 7, 8}))  # Union of sets
print(set1.intersection({3, 4, 5, 6}))

# Access elements by iterating through the set
for element in set1:
    print(element)
    
#  Set with duplicate elements (duplicate elements are ignored)
set2 = {1,1,1,2,2,2,3,3,3}
print(set2)
