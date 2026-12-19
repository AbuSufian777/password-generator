import secrets
import string

def ask_yes_no(question):
    return input(question + " (y/n): ").strip().lower() == "y"

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""
    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += "!@#$%^&*"
    if not characters:
        characters = string.ascii_letters
    return "".join(secrets.choice(characters) for _ in range(length))

def check_strength(password):
    score = 0
    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1
    if score >= 5:
        return "Strong"
    if score >= 3:
        return "Medium"
    return "Weak"

def main():
    try:
        length = int(input("Password length: "))
    except ValueError:
        print("Please enter a number.")
        return
    if length < 4:
        print("Length should be at least 4.")
        return
    password = generate_password(
        length,
        ask_yes_no("Include uppercase?"),
        ask_yes_no("Include lowercase?"),
        ask_yes_no("Include digits?"),
        ask_yes_no("Include symbols?"),
    )
    print("Generated password:", password)
    print("Strength:", check_strength(password))

if __name__ == "__main__":
    main()
