def vigenere_encrypt(text, key):
    result = ""
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)].upper()) - ord('A')
            result += chr((ord(char.upper()) - ord('A') + shift) % 26 + ord('A'))
            key_index += 1
        else:
            result += char

    return result


plaintext = input("Enter Message: ")
key = input("Enter Key: ")

ciphertext = vigenere_encrypt(plaintext, key)

print("\n===== VIGENERE CIPHER RESULT =====")
print("Plaintext :", plaintext)
print("Key       :", key)
print("Ciphertext:", ciphertext)