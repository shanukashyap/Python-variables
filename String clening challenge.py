# Original string
message = " Welcome To Python Programming Class "

# Remove extra spaces
clean_message = message.strip()
print(clean_message)

# Convert everything to lowercase
lowercase_message = clean_message.lower()
print(lowercase_message)

# Convert everything to uppercase
uppercase_message = clean_message.upper()
print(uppercase_message)

# Convert to title case
title_message = clean_message.title()
print(title_message)

# Replace "Python" with "Advanced Python"
replaced_message = clean_message.replace("Python", "Advanced Python")
print(replaced_message)

# Check whether the string starts with "Welcome"
starts_with_welcome = clean_message.startswith("Welcome")
print(starts_with_welcome)

# Check whether the string ends with "Class"
ends_with_class = clean_message.endswith("Class")
print(ends_with_class)

# Count occurrences of "o"
o_count = clean_message.count("o")
print(o_count)

# Find the position of "Programming"
programming_position = clean_message.find("Programming")
print(programming_position)

# Split the sentence into words
message_words = clean_message.split()
print(message_words)