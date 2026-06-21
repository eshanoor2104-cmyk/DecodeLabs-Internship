import string

def check_password_strength(password):
    length_score = len(password) >= 8
    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score = 0

    if length_score:
        score += 1
    if has_uppercase:
        score += 1
    if has_lowercase:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    print("\nPassword Analysis:")
    print("Length 8 or more:", "Yes" if length_score else "No")
    print("Uppercase letter:", "Yes" if has_uppercase else "No")
    print("Lowercase letter:", "Yes" if has_lowercase else "No")
    print("Number:", "Yes" if has_digit else "No")
    print("Symbol:", "Yes" if has_symbol else "No")

    if score <= 2:
        return "Weak Password"
    elif score == 3 or score == 4:
        return "Medium Password"
    else:
        return "Strong Password"


print("Password Strength Checker")
password = input("Enter your password: ")

result = check_password_strength(password)

print("\nResult:", result)