import unicodedata
from getpass import getpass

input_password = getpass("Enter a password to check its strength: ")


def check_password_strength(password):
    # Minimum length validation
    if len(password) < 8:
        print("Password is too short.")
        return

    # Common password check
    common_passwords = {
        "password",
        "password123",
        "12345678",
        "qwerty123",
        "admin123"
    }

    if password.lower() in common_passwords:
        print("Password is commonly used.")
        return

    # Character analysis flags
    has_uppercase = False
    has_digit = False
    has_symbol = False

    # Analyze each character
    for char in password:

        if char.isupper():
            has_uppercase = True

        if char.isdigit():
            has_digit = True

        category = unicodedata.category(char)

        if category.startswith(("S", "P")):
            has_symbol = True

    # Scoring is additive:
    # 1 point for meeting the minimum length,
    # plus 1 point for each additional character category present.
    total_score = 1 + has_uppercase + has_digit + has_symbol

    # Password strength classification
    if total_score == 1:
        print("Password is weak.")

    elif total_score == 2 or total_score == 3:
        print("Password is medium.")

    else:
        print("Password is strong.")


check_password_strength(input_password)