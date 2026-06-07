import hashlib

message = "Advanced Cryptography BIT4138"

hash_value = hashlib.sha256(message.encode()).hexdigest()

print("===== SHA-256 HASH GENERATION =====")
print("Original Message:")
print(message)

print("\nSHA-256 Hash:")
print(hash_value)