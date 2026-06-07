from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"BIT4138 Advanced Cryptography"

encrypted = cipher.encrypt(message)

print("===== AES ENCRYPTION =====")
print("Original Message:")
print(message.decode())

print("\nEncrypted Message:")
print(encrypted.decode())