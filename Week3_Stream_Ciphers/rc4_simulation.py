def simple_xor_encrypt(text, key):
    result = ""

    for i, char in enumerate(text):
        result += chr(ord(char) ^ ord(key[i % len(key)]))

    return result


plaintext = "ADVANCED CRYPTOGRAPHY"
key = "KEY"

ciphertext = simple_xor_encrypt(plaintext, key)
decrypted = simple_xor_encrypt(ciphertext, key)

print("===== RC4 SIMULATION =====")
print("Plaintext :", plaintext)
print("Encrypted :", ciphertext)
print("Decrypted :", decrypted)