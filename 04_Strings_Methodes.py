language = "Python language"

print(language.upper())
print(language.lower())
print(language.title())
print(" hello ".strip())
print("red, blue".split(","))
print("red blue".replace("red", "green"))
print(" ".join(["hello", "world"]))
name_str = "Alice"
print(f"Hello, {name_str}!")  # Using f-string for string formatting
 
# Indexing and slicing
sample_str = "Hello, World!"    
print(sample_str[0])  # First character
print(sample_str[-1])  # Last character
print(sample_str[0:5])  # Slicing from index 0 to 4
print(sample_str[7:])  # Slicing from index 7 to the end
print(sample_str[:5])  # Slicing from the start to index 4
print(sample_str[::2])  # Slicing with a step of 2
print(sample_str[::-1])  # Reversing the string
print(len(sample_str))  # Length of the string
print(sample_str.count("o"))  # Count occurrences of 'o'
print(sample_str.find("World"))  # Find the index of "World"