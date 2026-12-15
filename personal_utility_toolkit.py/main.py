
import utils
import math
import datetime


# Store all user activities
session_actions = []


# Main program
def main():

    print("=" * 40)
    print("       PERSONAL UTILITY TOOLKIT")
    print("=" * 40)

    while True:

        print("\nMAIN MENU")
        print("1. Temperature Converter")
        print("2. BMI Calculator")
        print("3. Password Generator")
        print("4. Exit")

        try:
            choice = input("\nEnter your choice (1-4): ").strip()

            # Option 1: Temperature converter
            if choice == "1":

                try:
                    celsius = float(input("Enter temperature in Celsius: "))

                    fahrenheit = utils.celsius_to_fahrenheit(celsius)

                    print(f"Temperature: {fahrenheit:.2f} Fahrenheit")

                    session_actions.append(
                        f"Converted {celsius}°C to {fahrenheit:.2f}°F"
                    )

                except ValueError:
                    print("Invalid input! Enter a valid number.")

            # Option 2: BMI calculator
            elif choice == "2":

                try:
                    weight = float(input("Enter your weight in kg: "))
                    height = float(input("Enter your height in metres: "))

                    if weight <= 0 or height <= 0:
                        raise ValueError("Weight and height must be positive.")

                    bmi = utils.calculate_bmi(weight, height)

                    print(f"Your BMI is: {bmi:.2f}")

                    session_actions.append(
                        f"Calculated BMI: {bmi:.2f}"
                    )

                except ValueError:
                    print("Invalid input! Enter positive numbers.")

            # Option 3: Password generator
            elif choice == "3":

                try:
                    length_input = input(
                        "Enter password length (press Enter for 12): "
                    ).strip()

                    if length_input == "":
                        length = 12
                    else:
                        length = int(length_input)

                    if length < 1:
                        raise ValueError("Length must be positive.")

                    password = utils.generate_password(length)

                    print(f"Generated Password: {password}")

                    session_actions.append(
                        f"Generated a password of {length} characters"
                    )

                except ValueError:
                    print("Invalid input! Enter a positive whole number.")

            # Option 4: Exit
            elif choice == "4":

                print("\nThank you for using Personal Utility Toolkit!")

                break

            else:
                print("Invalid choice! Select between 1 and 4.")

        except (EOFError, KeyboardInterrupt):
            print("\nProgram interrupted.")
            break

    # Display session summary
    print("\n" + "=" * 40)
    print("         SESSION SUMMARY")
    print("=" * 40)

    current_time = datetime.datetime.now()

    print("Date and Time:", current_time.strftime("%d-%m-%Y %H:%M:%S"))

    if session_actions:
        print("\nActivities performed:")

        for number, action in enumerate(session_actions, start=1):
            print(f"{number}. {action}")

    else:
        print("\nNo activities were performed.")

    print("\nTotal activities:", len(session_actions))
    print("=" * 40)


# Run the program
if __name__ == "__main__":
    main()
