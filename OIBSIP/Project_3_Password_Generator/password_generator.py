import random
import string
print("=== ADVANCED PASSWORD GENERATOR ===")
try:
    length = int(input("Enter password length: "))

    if length < 6:
        print("Password length should be at least 6 characters.")
    else:
        include_upper = input("Include uppercase letters? (y/n): ").lower() == "y"
        include_digits = input("Include numbers? (y/n): ").lower() == "y"
        include_symbols = input("Include symbols? (y/n): ").lower() == "y"
        characters = string.ascii_lowercase
        if include_upper:
            characters += string.ascii_uppercase
        if include_digits:
            characters += string.digits
        if include_symbols:
            characters += string.punctuation
        if not characters:
            print("No character set selected.")
        else:
            password = "".join(random.choice(characters) for _ in range(length))
            print("\nGenerated Password:", password)
except ValueError:
    print("Please enter a valid number.")
