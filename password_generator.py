import random
import string

print("=" * 40)
print("      RANDOM PASSWORD GENERATOR")
print("=" * 40)

while True:
    try:
        length = int(input("Enter password length (minimum 4): "))
        if length < 4:
            print("Password length must be at least 4.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")

include_special = input("Include special characters? (yes/no): ").lower()

characters = string.ascii_letters + string.digits

if include_special == "yes":
    characters += string.punctuation

password = [
    random.choice(string.ascii_uppercase),
    random.choice(string.ascii_lowercase),
    random.choice(string.digits)
]

if include_special == "yes":
    password.append(random.choice(string.punctuation))
else:
    password.append(random.choice(string.ascii_letters))

while len(password) < length:
    password.append(random.choice(characters))

random.shuffle(password)

final_password = "".join(password)

print("\nGenerated Password:")
print(final_password)

strength = ""

if length >= 12:
    strength = "Strong"
elif length >= 8:
    strength = "Medium"
else:
    strength = "Weak"

print("Password Strength:", strength)

while True:
    again = input("\nGenerate another password? (yes/no): ").lower()

    if again == "yes":
        password = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits)
        ]

        if include_special == "yes":
            password.append(random.choice(string.punctuation))
        else:
            password.append(random.choice(string.ascii_letters))

        while len(password) < length:
            password.append(random.choice(characters))

        random.shuffle(password)

        print("\nGenerated Password:")
        print("".join(password))

    elif again == "no":
        print("\nThank you for using Random Password Generator!")
        break
    else:
        print("Please enter yes or no.")