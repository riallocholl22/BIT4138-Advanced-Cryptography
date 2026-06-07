def lfsr(seed, taps, length):
    register = seed[:]
    output = []

    for _ in range(length):
        output.append(register[-1])

        feedback = 0
        for tap in taps:
            feedback ^= register[tap]

        register = [feedback] + register[:-1]

    return output


seed = [1, 0, 1, 1]
taps = [0, 1]

sequence = lfsr(seed, taps, 20)

print("===== LFSR GENERATOR =====")
print("Seed:", seed)
print("Generated Sequence:")
print(sequence)