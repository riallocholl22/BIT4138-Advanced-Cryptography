import hashlib

password = input("Enter Password: ")

hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("\n===== PASSWORD HASHING =====")
print("Original Password:", password)
print("Hashed Password:")
print(hashed_password)