"""
This is currently unable to find the key length on its own or to decrypt anything but a vignere (it may work with some mods for other ciphers)
"""

temp = []
ciphertext = input("ciphertext: ")
ciphertext = "".join(filter(str.isalnum, ciphertext)).upper()
freqs = {}
alphabet = list("abcdefghijklmnopqrstuvwxyz")


with open("/home/adam/Downloads/english_quadgrams.txt") as f:
    for line in f:
        split = line.split()
        t = int(split[1]) / 4224127912
        freqs[split[0]] = t
print(len(freqs))
import math


# VIGNERE DECRYPTER - from Jake and used as an example of what this can be used for.
def vignereDecrypt(Key, Cipher):
    X = 0
    CipherCounter = -1
    Encrypted = ""
    Key = Key.lower()
    Cipher = Cipher.lower()
    Cipher = Cipher.replace(" ", "")
    CipherLen = len(Cipher)
    KeyLen = len(Key)
    LoopNum = CipherLen // KeyLen

    while LoopNum >= X:
        for i in range(KeyLen):
            CipherCounter = CipherCounter + 1
            try:
                CipherLetter = Cipher[CipherCounter]
                CipherLetter = ord(CipherLetter)
                KeyLetter = Key[i]
                KeyLetter = ord(KeyLetter)
                KeyNumber = KeyLetter - 65
                FinalLetter = CipherLetter - KeyNumber
                if FinalLetter <= 64:
                    FinalLetter = FinalLetter + 26
                FinalLetter = chr(FinalLetter)
                FinalLetter.lower()
                Encrypted = Encrypted + FinalLetter
            except:
                X = X
        X = X + 1
    return Encrypted.upper()


def hillclimb(period, ciphertext, freqs, func):

    def fitness(
        ciphertext, freqs
    ) -> float:  # function to determine how close a string is to english, higher (less negative) is better
        fitness = 0
        L = len(ciphertext)
        for i in range(1, L - 3, 1):
            tetra = (
                ciphertext[i]
                + ciphertext[i + 1]
                + ciphertext[i + 2]
                + ciphertext[i + 3]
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

    """'
    K,k = keys
    L = length of ciphertext (in the fitness function)
    F, f, fold = fitnesses
    a,b = characters in the key
    j = index fix
    L,l = another index fix (only in the actual hillclimb)
    """
    K = ""
    for x in range(period):
        K += "A"
    F = -100
    while True:
        fold = F
        for i in range(0, period, 1):
            j = int(i)
            k = K
            b = k[i]
            fmax = F
            for a in alphabet:
                l = list(k)
                print(l)
                l[j] = a
                k = ""
                for letter in l:
                    k += letter
                p = func(k, ciphertext)
                f = fitness(p, freqs)
                if f > fmax:
                    fmax = f
                    b = a
            L = list(K)
            print(L)
            L[j] = b
            K = ""
            for letter in L:
                K += letter
            F = fmax
        if fold == F:
            break
    print(K)
    return K


key = hillclimb(9, ciphertext, freqs, vignereDecrypt)
