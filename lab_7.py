# 1. Write a Python program to create and write text into a file.
file = open("sample.txt", "w")  # Open file in write mode
file.write("Hello! This is a sample text file.\nWelcome to Python file handling.")
file.close()
print("File created and written successfully.")

# 2. Write a program to read the entire content of a text file.
file = open("sample.txt", "r")  # Open file in read mode
content = file.read()
print("File content:\n", content)
file.close()

# 3. Write a program to read a file line by line.
file = open("sample.txt", "r")
for line in file:
    print(line.strip())  # strip() removes extra newlines
file.close()

# 4. Write a program to count the number of words in a text file.
file = open("sample.txt", "r")
content = file.read()
words = content.split()
print("Total number of words:", len(words))
file.close()

# 5. Write a program to count the number of lines and characters in a file.
file = open("sample.txt", "r")
lines = file.readlines()
num_lines = len(lines)
num_chars = sum(len(line) for line in lines)
print("Number of lines:", num_lines)
print("Number of characters:", num_chars)
file.close()

# 6. Write a program to display only even-numbered lines from a file.
file = open("sample.txt", "r")
lines = file.readlines()
print("Even-numbered lines:")
for i in range(1, len(lines), 2):  # index starts from 0, so even line = index 1, 3, 5...
    print(lines[i].strip())
file.close()

# 7. Write a program to write multiple lines of input from the user into a file.
file = open("user_input.txt", "w")
print("Enter multiple lines (type 'end' to finish):")
while True:
    line = input()
    if line.lower() == "end":
        break
    file.write(line + "\n")
file.close()
print("User input saved to 'user_input.txt'.")

# 8. Write a program to append new content to an existing file.
file = open("sample.txt", "a")  # 'a' mode = append
file.write("\nThis is an additional line appended to the file.")
file.close()
print("Content appended successfully.")

# 9. Write a program to copy the contents of one file into another.
source = open("sample.txt", "r")
destination = open("copy_sample.txt", "w")
for line in source:
    destination.write(line)
source.close()
destination.close()
print("File copied successfully to 'copy_sample.txt'.")

# 10. Write a program to read a file and convert its content to uppercase.
file = open("sample.txt", "r")
content = file.read()
file.close()

file_upper = open("uppercase_sample.txt", "w")
file_upper.write(content.upper())
file_upper.close()
print("File content converted to uppercase and saved as 'uppercase_sample.txt'.")

# 11. Write a program to search for a particular word in a file.
word = input("Enter word to search: ")
with open("sample.txt", "r") as f:
    content = f.read()
if word in content:
    print(f"'{word}' found in file.")
else:
    print(f"'{word}' not found.")

# 12. Write a program to count the occurrence of a specific word in a file.
word = input("Enter word to count: ")
with open("sample.txt", "r") as f:
    content = f.read().split()
count = content.count(word)
print(f"'{word}' occurs {count} times.")

# 13. Write a program to read numbers from a file and display their sum and average.
with open("numbers.txt", "r") as f:
    numbers = [float(num) for num in f.read().split()]
total = sum(numbers)
avg = total / len(numbers)
print("Sum:", total)
print("Average:", avg)

# 14. Write a program to display the longest line in a file.
with open("sample.txt", "r") as f:
    lines = f.readlines()
longest = max(lines, key=len)
print("Longest line:\n", longest)

# 15. Write a program to replace a word in a file with another word.
old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

with open("sample.txt", "r") as f:
    content = f.read()

content = content.replace(old_word, new_word)

with open("sample.txt", "w") as f:
    f.write(content)

print("Word replaced successfully.")

# 16. Write a program to display the first and last lines of a file.
with open("sample.txt", "r") as f:
    lines = f.readlines()
print("First line:", lines[0].strip())
print("Last line:", lines[-1].strip())

# 17. Write a program to remove blank lines from a file.
with open("sample.txt", "r") as f:
    lines = f.readlines()

non_blank = [line for line in lines if line.strip() != ""]

with open("sample_no_blanks.txt", "w") as f:
    f.writelines(non_blank)

print("Blank lines removed and saved to 'sample_no_blanks.txt'.")

# 18. Write a program to read a file and store only unique words into another file.
with open("sample.txt", "r") as f:
    words = f.read().split()
unique_words = sorted(set(words))

with open("unique_words.txt", "w") as f:
    f.write(" ".join(unique_words))

print("Unique words saved to 'unique_words.txt'.")

# 19. Write a program to sort all words in a file alphabetically and save to a new file.
with open("sample.txt", "r") as f:
    words = f.read().split()
words.sort()

with open("sorted_words.txt", "w") as f:
    f.write(" ".join(words))

print("Words sorted and saved to 'sorted_words.txt'.")

# 20. Write a program to merge two text files into a third file.
with open("file1.txt", "r") as f1, open("file2.txt", "r") as f2:
    data = f1.read() + "\n" + f2.read()

with open("merged.txt", "w") as f3:
    f3.write(data)

print("Files merged successfully into 'merged.txt'.")

# 21. Write a Python program to create and write data into a CSV file.
import csv
data = [["Name", "Marks"], ["Amit", 85], ["Riya", 90], ["Raj", 78]]
with open("students.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerows(data)
print("CSV file 'students.csv' created.")

# 22. Write a program to read data from a CSV file and display it.
import csv
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# 23. Write a program to read a CSV file and calculate the average of numeric columns.
import csv
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    marks = [int(row[1]) for row in reader]
avg = sum(marks) / len(marks)
print("Average Marks:", avg)

# 24. Write a program to count the number of rows and columns in a CSV file.
import csv
with open("students.csv", "r") as f:
    reader = list(csv.reader(f))
rows = len(reader)
cols = len(reader[0])
print(f"Rows: {rows}, Columns: {cols}")

# 25. Write a program to append a new record to an existing CSV file.
import csv
with open("students.csv", "a", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["Neha", 88])
print("Record appended successfully.")

# 26. Write a program to copy data from one CSV file to another.
import csv
with open("students.csv", "r") as src, open("copy_students.csv", "w", newline='') as dest:
    for line in src:
        dest.write(line)
print("CSV data copied successfully.")

# 27. Write a program to display specific columns (like Name and Marks) from a CSV file.
import csv
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["Name"], "-", row["Marks"])

# 28. Write a program to find and display the highest marks from a CSV file.
import csv
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    highest = max(reader, key=lambda x: int(x["Marks"]))
print("Highest Marks:", highest["Marks"], "by", highest["Name"])

# 29. Write a program to search a record in a CSV file based on student name.
import csv
name = input("Enter student name: ")
found = False
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["Name"].lower() == name.lower():
            print("Record found:", row)
            found = True
if not found:
    print("Record not found.")
  
# 30. Write a program to combine multiple CSV files into one single file.
import csv
files = ["students.csv", "copy_students.csv"]
with open("combined.csv", "w", newline='') as out_file:
    writer = csv.writer(out_file)
    for filename in files:
        with open(filename, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                writer.writerow(row)
print("All CSV files merged into 'combined.csv'.
