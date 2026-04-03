COMMON_PASSWORD = ["123456", "password", "123456789", "qwerty", "abc123"]

def check_password(password):
    score = 0

    length_ok = len(password) >= 12
    upper = any(char.isupper() for char in password)
    lower = any(char.islower() for char in password)
    digit = any(char.isdigit() for char in password)
    special = any(not char.isalnum() for char in password)

    if length_ok:
        score += 1
    else:
        print("❌ Password is too short (min 12 chars).")

    if upper and lower:
        score += 1
    else:
        print("❌ Must contain both uppercase and lowercase letters.")

    if digit:
        score += 1
    else:
        print("❌ Must contain at least one digit.")

    if special:
        score += 1
    else:
        print("❌ Must contain at least one special character.")

    return score


def get_strength(password, score):
    if password.lower() in COMMON_PASSWORD:
        return "Very Weak", "Instantly cracked (common password)"

    if score <= 1:
        return "Weak", "Can be cracked in seconds"
    elif score == 2:
        return "Moderate", "Can be cracked in minutes or hours"
    elif score == 3:
        return "Strong", "May take days to crack"
    else:
        return "Very Strong", "May take years to crack"


def main():
    password1 = input("Enter your password: ")

    score = check_password(password1)
    strength, crack_time = get_strength(password1, score)

    print("\n---- Password Analysis ----")
    print(f"Password: {password1}")
    print(f"Score: {score}/4")
    print(f"Strength: {strength}")
    print(f"Estimated Crack Time: {crack_time}")


main()
