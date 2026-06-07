from cryptography.fernet import Fernet

key = Fernet.generate_key()

print("===== AES KEY GENERATION =====")
print("Generated Key:")
print(key.decode())