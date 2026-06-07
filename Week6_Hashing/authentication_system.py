import hashlib

stored_password = "Cyber@123"

stored_hash = hashlib.sha256(
    stored_password.encode()
).hexdigest()

login_password = input("Enter Password: ")

login_hash = hashlib.sha256(
    login_password.encode()
).hexdigest()

print("\n===== AUTHENTICATION SYSTEM =====")

if login_hash == stored_hash:
    print("Authentication Successful")
else:
    print("Authentication Failed")