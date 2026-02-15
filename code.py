str1 = input("Enter the string: ")

# Convert to lowercase (case-insensitive)
str1 = str1.lower()

# Remove spaces
str1 = str1.replace(" ", "")

# Reverse the string
str2 = str1[::-1]

if str1 == str2:
    print("This is a palindrome")
else:
    print("This is not a palindrome")
