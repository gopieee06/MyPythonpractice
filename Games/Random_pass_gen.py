import random
import string
password = ""
passwordLength = int(input("enter the length of the password: "))
characters = string.ascii_letters + string.digits + string.punctuation

# List comprehension to generate a password of the specified length
password +="".join([random.choice(characters) for i in range(passwordLength)])

# for i in range(passwordLength):
#     if passwordLength > 12 or passwordLength < 6:
#         print("Password length should be between 6 and 12 characters.")
#         exit(1)
#     else:
#         password += random.choice(characters)
    
print(f"Your password is: {password}")