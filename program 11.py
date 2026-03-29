# Step 1: Writing data to a file
file = open("sample.txt", "w")
file.write("Hello, this is the first line.\n")
file.write("This file demonstrates file handling in Python.\n")
file.close()

print("Data written to file.")

# Step 2: Reading the file
file = open("sample.txt", "r")
content = file.read()
print("\nReading file contents:")
print(content)
file.close()

# Step 3: Appending new data
file = open("sample.txt", "a")
file.write("This line is appended to the file.\n")
file.close()

print("\nData appended to file.")

# Step 4: Reading again to show updated content
file = open("sample.txt", "r")
content = file.read()
print("\nUpdated file contents:")
print(content)
file.close()