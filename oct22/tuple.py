# Activity-1

# Given the tuple: fruits = ("apple", "banana", "cherry", "mango", "banana")

# Address the following:
# Determine the length of the fruits tuple.
# Identify the index of the initial occurrence of "banana".
# Attempt to modify "cherry" to "grape" within the tuple. Explain the outcome and the reason behind it.
# Transform the tuple into a list, make a modification, and then convert it back to a tuple

fruits = ("apple", "banana", "cherry", "mango", "banana")

# question-1

print(len(fruits))

# question-2

print(fruits.index("banana"))

# Question-3

fruit_list = list(fruits)
fruit_list[2]= "grapes"
fruits = tuple(fruit_list)
print(fruits)

# question-4

new_list = list(fruits)
new_list[4]= "custard apple"
fruits = tuple(new_list)
print(fruits)


# Activity-2

# Given the following tuples:
# colors = ("red", "green", "blue")
# shapes = ("circle", "square", "triangle")
# Perform the following operations:
# Combine colors and shapes to create a new tuple called art.
# Demonstrate how to repeat a tuple, specifically colors three times.
# Extract and print the middle element from the art tuple using slicing.
# Verify if the string "square" exists within the art tuple


colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")

# Question-1

art=colors+shapes
print(art)

# Question-2

print(colors*3)

# Question-3

print(art[2:4])

# Question-4

if art=="square":
    print("Yes")
else:
    print("No")


# Activity-3

# Given the following list of student marks:

# marks = (78, 85, 69, 90, 85)

# Perform the following operations:
# Determine the highest and lowest marks.
# Count the occurrences of the mark 85.
# Calculate the average marks using the sum() and len() functions.


marks = (78, 85, 69, 90, 85)

# Question-1

print("Higest mark:",max(marks),"and","Lowest marks:",min(marks))

# Question-2

print("Occurences of mark 85:",marks.index(85))

# Question-3

t=sum(marks)/len(marks)
print("Average",t)

# Activity-4


# Calculate the total annual rainfall.
# Determine the average monthly rainfall.
# Identify the month(s) with exactly 120 mm of rainfall. (Hint: Consider using enumerate() or .count().)
# Find the highest and lowest rainfall values recorded.

monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)


# Question-1

print("Total annula rainfall:",sum(monthly_rainfall))

# Question-2

avg=sum(monthly_rainfall)/len(monthly_rainfall)
print("Average:",avg)

# Question-3

total_rainfall = monthly_rainfall.count(120)
print(total_rainfall)

# Question-4

print("Max:",max(monthly_rainfall),"and","Min:",min(monthly_rainfall))