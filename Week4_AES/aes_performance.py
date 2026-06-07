from cryptography.fernet import Fernet
import time

key = Fernet.generate_key()
cipher = Fernet(key)

data = b"CRYPTOGRAPHY" * 10000

start = time.time()

encrypted = cipher.encrypt(data)

end = time.time()

print("===== AES PERFORMANCE TEST =====")
print("Data Size:", len(data), "bytes")
print("Execution Time:", end - start, "seconds")