
import random
import string


# 1. Celsius to Fahrenheit converter
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


# 2. BMI calculator
def calculate_bmi(weight_kg, height_m):
    return weight_kg / (height_m ** 2)


# 3. Password generator
def generate_password(length=12):
    if length < 1:
        raise ValueError("Password length must be at least 1.")

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(
        random.choice(characters) for _ in range(length)
    )

    return password
