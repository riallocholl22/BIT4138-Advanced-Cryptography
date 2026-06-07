def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    return result


tests = [
    ("HELLO", 3),
    ("NETWORK", 5),
    ("SECURITY", 10),
    ("CRYPTOGRAPHY", 7)
]

print("===== CIPHER TEST RESULTS =====\n")

for message, key in tests:
    encrypted = encrypt(message, key)

    print(f"Message : {message}")
    print(f"Key     : {key}")
    print(f"Output  : {encrypted}")
    print("-" * 30)