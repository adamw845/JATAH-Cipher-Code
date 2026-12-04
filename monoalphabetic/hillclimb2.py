'''
This is an attempt to use the hillclimber to solve playfairs by incrementally improving the grid until the correct grid is found.
'''

temp =[]
ciphertext = input("ciphertext: ")
ciphertext = ''.join(filter(str.isalnum, ciphertext)).upper()
freqs ={}
alphabet = list("abcdefghijklmnopqrstuvwxyz").upper()


with open("/home/adam/Downloads/english_quadgrams.txt") as f:
    for line in f:
        split = line.split()
        t = int(split[1]) / 4224127912
        freqs[split[0]] = t
print(len(freqs))
import math
import random


def swapColumns(grid,col1,col2):
    pass# need to implement this, need



def swapRows(grid,swap1,swap2):
    rows = [grid[:5], grid[5:10], grid[10:15], grid[15:20], grid[20:]]
    temp1 = rows[swap1]
    temp2 = rows[swap2]
    rows[swap1] = temp2
    rows[swap2] = temp1
    k = []
    for i in rows:
        for j in i:
            k.append(j)
    return k

def reflect(grid):
    return grid.reverse()

def swapletters(grid,letter1,letter2):
    temp1 = grid[letter1]
    temp2 = grid[letter2]
    grid[letter1] = temp2
    grid[letter2] = temp1
    return grid


#playfair DECRYPTER - from jamie and used to allow keyfinding of playfairs.
def decrypt(ciphertext, table): #by Jamie


    ciphertext = ciphertext.replace(" ", "")
    ciphertext = ciphertext.replace(",", "")
    ciphertext = ciphertext.replace("'", "")
    ciphertext = ciphertext.upper()
    templist=list(ciphertext)
    clist=[]
    for i in range((len(ciphertext)//2)):
        clist.append([])
        clist[i].append(templist.pop(0))
        clist[i].append(templist.pop(0))
    if len(templist)>0:
        clist.append([])
        clist[i+1].append(templist.pop(0))
        clist[i+1].append("?")
    plaintext=""
    for pair in clist:
        pos1=table.index(pair[0])
        pos2=table.index(pair[1])
        if pos1//5==pos2//5:
            pos1d=pos1-1
            pos2d=pos2-1
            if pos1d//5 != pos1//5:
                pos1d+=5
            if pos2d//5 != pos2//5:
                pos2d+=5
        elif pos1%5==pos2%5:
            pos1d=pos1-5
            pos2d=pos2-5
            if pos1d<0:
                pos1d+=25
            if pos2d<0:
                pos2d+25
        else:
            pos1d=((pos1//5)*5)+(pos2%5)
            pos2d=((pos2//5)*5)+(pos1%5)
        pair=table[pos1d]+table[pos2d]
        plaintext+=pair
    return plaintext

def hillclimb(period, ciphertext, freqs, func):

    def fitness(ciphertext, freqs) -> float: #function to determine how close a string is to english, higher (less negative) is better
        fitness = 0
        L = len(ciphertext)
        for i in range(1,L-3,1):
            tetra = ciphertext[i] + ciphertext[i+1] + ciphertext[i+2] + ciphertext[i+3]
            fe = freqs[tetra]
            if fe < 0.0000000001:
                tolog = 0.0000000001
            else:
                tolog = fe
            logged = math.log(tolog)
            fitness += logged
        fitness = fitness / (L-3)
        return fitness

    ''''
    K,k = keys
    L = length of ciphertext (in the fitness function)
    F, f, fold = fitnesses
    a,b = characters in the key
    j = index fix
    L,l = another index fix (only in the actual hillclimb)
    '''
    K = alphabet.shuffle()
    F = -100
    while True:
        fold = F
        choice = random.randint(1,4)
        match choice: #using a case match to avoid long if elif chains
            case 1:
                col1 = random.randint(0,4)
                col2 = random.randint(0,4)
                while col1 == col2:
                    col2 = random.randint(0,4)
                k = swapColumns(K,col1,col2)
            case 2:
                row1 = random.randint(0,4)
                row2 = random.randint(0,4)
                while row1 == row2:
                    row2 = random.randint(0,4)
                k = swapRows(K,row1,row2)
            case 3:
                k = reflect(K)
            case 4:
                letter1 = random.randint(0,24)
                letter2 = random.randint(0,24)
                while letter1 == letter2:
                    letter2 = random.randint(0,24)
                swapletters(K,letter1,letter2)
            
            case _:
                print("how tf did that happen lads")
                break
        p = decrypt(ciphertext, k)
        f = fitness(p, freqs)
        if f > F:
            F = f
            K = k
        if fold == F:
            break
    print(K)
    return K


key = hillclimb(6, ciphertext, freqs, decrypt)
