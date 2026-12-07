
import string
import secrets


def generate_password(length):

    # Character categories
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_+=?"

    # Combine all characters
    all_characters = lowercase + uppercase + numbers + symbols

    # Ensure at least one character from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(numbers),
        secrets.choice(symbols)
    ]

    # Generate remaining characters
    for i in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Shuffle the password
    secrets.SystemRandom().shuffle(password)

    # Convert list into a string
    return ''.join(password)


# Main application
print("================================")
print("       PASSWORD GENERATOR")
print("================================")

while True:

    try:
        length = int(input("\nEnter password length (minimum 4): "))

        if length < 4:
            print("Password length must be at least 4.")
            continue

        password = generate_password(length)

        print("\nYour Generated Password is:")
        print(password)

        choice = input(
            "\nDo you want to generate another password? (yes/no): "
        ).lower()

        if choice != "yes":
            print("\nThank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")
