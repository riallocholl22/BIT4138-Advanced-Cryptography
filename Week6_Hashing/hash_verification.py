import hashlib

message = "BIT4138"

hash1 = hashlib.sha256(
    message.encode()
).hexdigest()

hash2 = hashlib.sha256(
    message.encode()
).hexdigest()

print("===== HASH VERIFICATION =====")

print("Hash 1:")
print(hash1)

print("\nHash 2:")
print(hash2)

print("\nMatch:", hash1 == hash2)