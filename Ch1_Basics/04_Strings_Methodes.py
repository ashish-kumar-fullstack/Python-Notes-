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

for n in range(1, 6):
    print(f"Number: {n}")  # Using f-string in a loop
    
names = ["Alice", "Bob", "Charlie"]
for index, name in enumerate(names):
    print(f"Index: {index}, Name: {name}")  # Using f-string with enumerate
    
scores = [85, 90, 78]

for name, score in zip(names, scores):
    print(f"{name} scored {score} points.")  # Using f-string with zip