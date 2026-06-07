from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"BIT4138 Advanced Cryptography"

encrypted = cipher.encrypt(message)

decrypted = cipher.decrypt(encrypted)

print("===== AES DECRYPTION =====")
print("Encrypted:")
print(encrypted.decode())

print("\nDecrypted:")
print(decrypted.decode())