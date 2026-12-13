# Dictionaries
dict1 = {"name": "Ashish", "age": 21, "city": "Muzaffarnagar"}
print(dict1)
print(type(dict1))
print(len(dict1))
print(dict1["name"])
print(dict1["age"])
print(dict1["city"])

print("name" in dict1)  # Check if a key is in the dictionary
print("country" not in dict1)  # Check if a key is not in the dictionary
print(dict1.keys())  # Get all keys
print(dict1.values())  # Get all values
print(dict1.items())  # Get all key-value pairs

print(dict1.get("name"))  # Get value for a key
print(dict1.get("country", "Key not found"))  # Get value for a key that does not exist
print(dict1.get("city", "Key not found"))  # Get value for a key with a default value

