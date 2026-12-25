import secrets
import string

def ask_yes_no(question):
    return input(question + " (y/n): ").strip().lower() == "y"

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    groups = []
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*")
    if not groups:
        groups = [string.ascii_letters]
    if length < len(groups):
        raise ValueError("length is too short for the selected character types")
    characters = "".join(groups)
    password_chars = [secrets.choice(group) for group in groups]
    password_chars += [secrets.choice(characters) for _ in range(length - len(groups))]
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)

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
