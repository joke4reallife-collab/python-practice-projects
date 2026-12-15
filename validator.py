# CLASS ACTIVITY 12.3a
# Custom module: validator.py

def is_valid_email(email):
    return '@' in email and '.' in email


def is_strong_password(pwd):
    return len(pwd) >= 8 and any(char.isdigit() for char in pwd)


def is_positive(number):
    return number > 0


# Test the functions
print(is_valid_email("janet@gmail.com"))  # True
print(is_strong_password("Janet123"))     # True
print(is_positive(10))                    # True
print(is_positive(-5))                    # False


def is_valid_email(email):
    return '@' in email and '.' in email


def is_strong_password(pwd):
    return len(pwd) >= 8 and any(char.isdigit() for char in pwd)


def is_positive(number):
    return number > 0                   # False
