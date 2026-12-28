import string


COMMON_PASSWORDS = {
    "password",
    "123456",
    "123456789",
    "qwerty",
    "abc123",
    "password123",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
}


def has_sequence(password):
    lowered = password.lower()
    sequences = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl", "zxcvbnm"]
    for sequence in sequences:
        for index in range(len(sequence) - 3):
            part = sequence[index:index + 4]
            if part in lowered or part[::-1] in lowered:
                return True
    return False


def has_repeat(password):
    for index in range(len(password) - 2):
        if password[index] == password[index + 1] == password[index + 2]:
            return True
    return False


def check_strength(password):
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if not password:
        raise ValueError("password cannot be empty")
    checks = {
        "length_at_least_8": len(password) >= 8,
        "length_at_least_12": len(password) >= 12,
        "has_lowercase": any(char.islower() for char in password),
        "has_uppercase": any(char.isupper() for char in password),
        "has_digit": any(char.isdigit() for char in password),
        "has_symbol": any(char in string.punctuation for char in password),
    }
    score = sum(checks.values())
    problems = []
    if password.lower() in COMMON_PASSWORDS:
        score = min(score, 1)
        problems.append("common password")
    if has_sequence(password):
        score -= 1
        problems.append("easy sequence")
    if has_repeat(password):
        score -= 1
        problems.append("repeated character")
    score = max(0, min(score, 6))
    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    else:
        label = "Strong"
    return {"score": score, "max_score": 6, "label": label, "checks": checks, "problems": problems}


def format_result(password):
    result = check_strength(password)
    lines = [f"Strength: {result['label']} ({result['score']}/{result['max_score']})"]
    for name, passed in result["checks"].items():
        mark = "yes" if passed else "no"
        lines.append(f"{name}: {mark}")
    if result["problems"]:
        lines.append("Problems: " + ", ".join(result["problems"]))
    return "\n".join(lines)


def main():
    sample_passwords = ["abc", "password123", "Study2026", "River#Moon42Sky"]
    for password in sample_passwords:
        print(format_result(password))
        print()


if __name__ == "__main__":
    main()
