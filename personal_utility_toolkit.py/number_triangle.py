# PRACTICE QUESTION — Topic 6
# Number Pattern Printer

# Step 1: Ask the user to enter a number between 1 and 20
N = int(input("Enter a number between 1 and 20: "))

# Validate the number using a while loop
while N < 1 or N > 20:
    print("Invalid input! Please enter a number between 1 and 20.")
    N = int(input("Enter a number between 1 and 20: "))

# Step 2: Print the descending triangle using for and range()
print("\nDescending Triangle:")

for row in range(1, N + 1):
    for number in range(N, N - row, -1):
        print(number, end=" ")
    print()