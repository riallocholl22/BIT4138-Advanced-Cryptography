from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)

public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

with open("private_key.pem", "wb") as file:
    file.write(private_pem)

with open("public_key.pem", "wb") as file:
    file.write(public_pem)

print("===== RSA KEY PAIR GENERATION =====")
print("RSA Private Key saved as private_key.pem")
print("RSA Public Key saved as public_key.pem")
print("\nPublic Key Preview:")
print(public_pem.decode()[:300])