message = input("Enter Message: ")

while True:
    try:
        key = int(input("Enter Key (1-25): "))

        if 1 <= key <= 25:
            break

        print("Error: Key must be between 1 and 25")

    except ValueError:
        print("Error: Enter numbers only")

print("\n===== VALIDATION SUCCESSFUL =====")
print("Message:", message)
print("Key:", key)