import random

sequence = [random.randint(0, 1) for _ in range(100)]

zeros = sequence.count(0)
ones = sequence.count(1)

print("===== RANDOMNESS TEST =====")
print("Sequence Length:", len(sequence))
print("Zeros:", zeros)
print("Ones :", ones)

if abs(zeros - ones) <= 20:
    print("\nResult: Randomness appears balanced")
else:
    print("\nResult: Randomness appears biased")