import time

message = "CRYPTOGRAPHY" * 10000

start = time.time()

encrypted = "".join(
    chr((ord(c) + 3) % 256)
    for c in message
)

end = time.time()

print("===== PERFORMANCE TEST =====")
print("Characters Processed:", len(message))
print("Execution Time:", end - start, "seconds")