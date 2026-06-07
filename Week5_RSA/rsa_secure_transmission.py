from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

private_key_receiver = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key_receiver = private_key_receiver.public_key()

sender_message = b"Confidential message from sender to receiver"

encrypted_message = public_key_receiver.encrypt(
    sender_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

decrypted_message = private_key_receiver.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("===== RSA SECURE MESSAGE TRANSMISSION =====")
print("Sender Message:", sender_message.decode())
print("Encrypted Transmission:", encrypted_message[:80])
print("Receiver Decrypted Message:", decrypted_message.decode())