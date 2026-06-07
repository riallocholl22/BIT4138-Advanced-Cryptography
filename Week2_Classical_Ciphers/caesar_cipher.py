def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


message = input("Enter Message: ")
shift = int(input("Enter Key: "))

encrypted = encrypt(message, shift)

print("\n===== CAESAR CIPHER RESULT =====")
print("Original Message :", message)
print("Encrypted Message:", encrypted)