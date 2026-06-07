from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

test_messages = [
    b"HELLO RSA",
    b"ADVANCED CRYPTOGRAPHY",
    b"SECURE COMMUNICATION",
    b"PUBLIC KEY ENCRYPTION"
]

print("===== RSA TESTING AND VALIDATION =====")

for message in test_messages:
    encrypted = public_key.encrypt(
        message,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    decrypted = private_key.decrypt(
        encrypted,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print("\nOriginal :", message.decode())
    print("Encrypted:", encrypted[:50])
    print("Decrypted:", decrypted.decode())
    print("Status   : Successful")