password = input("Enter sample password: ")

if len(password) < 8:
    print("WEAK - Password must have 8 characters")

elif not any(c.isupper() for c in password):
    print("Add one capital letter")

elif not any(c.islower() for c in password):
    print("Add one small letter")

elif not any(c.isdigit() for c in password):
    print("Add one number")

elif not any(c in "!@#$%^&*" for c in password):
    print("Add one special character")

else:
    print("STRONG PASSWORD")