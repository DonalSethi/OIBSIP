import random
import string


def generate_password(length, character_types):
    characters = ""

    if "uppercase" in character_types:
        characters += string.ascii_uppercase

    if "lowercase" in character_types:
        characters += string.ascii_lowercase

    if "numbers" in character_types:
        characters += string.digits

    if "symbols" in character_types:
        characters += string.punctuation

    password = "".join(random.choice(characters) for _ in range(length))

    return password


while True:
    print("\n===== RANDOM PASSWORD GENERATOR =====")

    # Get password length
    while True:
        try:
            length = int(input("Enter password length (minimum 8): "))

            if length < 8:
                print("❌ Password length must be at least 8 characters.")
            else:
                break

        except ValueError:
            print("❌ Please enter a valid number.")

    # Choose character types
    print("\nChoose character types to include:")
    print("1. Uppercase letters (A-Z)")
    print("2. Lowercase letters (a-z)")
    print("3. Numbers (0-9)")
    print("4. Symbols (!@#$...)")

    while True:
        choices = input(
            "Enter your choices separated by spaces (e.g. 1 2 3): "
        ).split()

        valid_choices = {"1", "2", "3", "4"}
        selected_choices = set(choices)

        if not selected_choices.issubset(valid_choices):
            print("❌ Please choose only options 1, 2, 3, or 4.")
        elif len(selected_choices) < 2:
            print("❌ Please select at least 2 character types.")
        else:
            break

    character_types = set()

    if "1" in selected_choices:
        character_types.add("uppercase")

    if "2" in selected_choices:
        character_types.add("lowercase")

    if "3" in selected_choices:
        character_types.add("numbers")

    if "4" in selected_choices:
        character_types.add("symbols")

    # Generate password
    password = generate_password(length, character_types)

    print("\n✅ Generated Password:")
    print(password)

    # Generate another password
    again = input("\nGenerate another password? (y/n): ").lower()

    if again != "y":
        print("Thank you for using the Password Generator!")
        break