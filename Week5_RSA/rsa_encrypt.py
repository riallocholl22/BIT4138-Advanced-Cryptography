from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

with open("public_key.pem", "rb") as file:
    public_key = serialization.load_pem_public_key(file.read())

message = b"BIT4138 RSA Secure Message"

ciphertext = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

with open("encrypted_message.bin", "wb") as file:
    file.write(ciphertext)

print("===== RSA PUBLIC KEY ENCRYPTION =====")
print("Original Message:", message.decode())
print("Encrypted message saved as encrypted_message.bin")
print("Ciphertext Preview:")
print(ciphertext[:80])