from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"BIT4138 Advanced Cryptography"

encrypted = cipher.encrypt(message)
decrypted = cipher.decrypt(encrypted)

print("=" * 50)
print("ADVANCED CRYPTOGRAPHY TEST")
print("=" * 50)
print("Generated Key:", key.decode())
print("\nEncrypted Message:")
print(encrypted.decode())
print("\nDecrypted Message:")
print(decrypted.decode())