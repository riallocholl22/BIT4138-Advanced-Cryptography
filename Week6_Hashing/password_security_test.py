import hashlib

passwords = [
    "123456",
    "password",
    "Cyber@123",
    "AdvancedCrypto2026!"
]

print("===== PASSWORD SECURITY TEST =====\n")

for password in passwords:

    hashed = hashlib.sha256(
        password.encode()
    ).hexdigest()

    print("Password:", password)
    print("Hash:", hashed[:40] + "...")
    print("-" * 50)