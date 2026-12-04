freqs = {}
with open("/home/adam/Downloads/english_quadgrams.txt") as f:
    for line in f:
        split = line.split()
        t = int(split[1]) / 4224127912
        freqs[split[0]] = t
print(len(freqs))
import math


def fitness(
    ciphertext, freqs
) -> float:  # function to determine how close a string is to english, higher (less negative) is better
    fitness = 0
    L = len(ciphertext)
    for i in range(1, L - 3, 1):
        tetra = (
            ciphertext[i] + ciphertext[i + 1] + ciphertext[i + 2] + ciphertext[i + 3]
        )
        try:
            fe = freqs[tetra]
        except:
            fe = 0.0000000001
        if fe < 0.0000000001:
            tolog = 0.0000000001
        else:
            tolog = fe
        logged = math.log(fe)
        fitness += logged
    fitness = fitness / (L - 3)
    return fitness


ciphertext = input("ciphertest: ")

test = fitness(ciphertext, freqs)
print(test)
