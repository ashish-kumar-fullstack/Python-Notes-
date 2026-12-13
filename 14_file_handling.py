#  working with .txt


# Opening a file 

# file = open("text.txt","r").    open(<fileName with extension>, <mode>)

# close a file 

#   file.close()

#   Mode	    Description
#   r	        Read a file
#   w	        Write a file (overwrites existing content)
#   a	        Append content at the end
#   x	        Create a na binary file
#   wb	        Write a binary file


# reading a file


"""file = open("text.txt","r")
content = file.read()
print(content)
file.close()
"""

# reading a file using readline()
"""file = open("text.txt","r")
line = file.readlew file; gives an error if it exists
#   r+	        Read and write
#   w+	        Write and read (overwrites existing content)
#   a+	        Append and read
#   rb	        Read ine()
print(line)
file.close()"""


# reading a file using readlines() and iterating over the lines it returns a list of lines
"""file = open("text.txt","r")
lines = file.readlines()
# print(lines)
for line in lines:
    print(line)

file.close()"""

# writing a file  it deletes the existing content if any exists
"""file = open("text.txt","w")
file.write("Hello World!")
file.close()"""

# appending content at the end of the file it does not delete the existing content
"""file = open("text.txt","a")
file.write("\n New text added ")
file.close()"""


# using with statement to open a file and automatically close it when done
"""
with open("text.txt","r") as file:
    content = file.read()
    print(content)"""


# create a file 
"""file = open("new_file.txt","x")
file.close()
"""
# import os module
import os # operating system module 

# deleting a file 

# os.remove("new_file.txt")

# check the file exists?

# print(os.path.exists("new_file.txt"))





# file position tell(), seek()

# tell() returns the current position of the file pointer
# seek() moves the file pointer to the specified position
"""
file = open("text.txt","r")
file.seek(20)
print(file.tell())
content = file.read()
print(content)
print(file.tell())
file.close()
"""


# project 
# Create a TODO application using file handling