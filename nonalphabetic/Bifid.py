def index_2d(mylist, v):
    for i, x in enumerate(mylist):
        if v in x:
            return i+1, x.index(v)+1

ciphertext=input("ctext: ")
ciphertext = "".join(filter(str.isalnum, ciphertext))
plaintext=""
square = [
    ["P", "R", "I", "S", "M"],
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "K", "L"],
    ["N", "O", "Q", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]
for pairbuild in ciphertext:
    xcoord, ycoord=index_2d(square,pairbuild)
    plaintext = plaintext + str(xcoord) + str(ycoord)
#print(plaintext)

cutlen=int(len(plaintext)/2)
firsthalf=plaintext[0:cutlen]
secondhalf=plaintext[cutlen:len(plaintext)]
#print(firsthalf,secondhalf)
firsthalf=list(firsthalf)
secondhalf=list(secondhalf)
ciphertext=""
for joinloop in range(cutlen):
    ciphertext+=(firsthalf.pop(0))
    ciphertext+=(secondhalf.pop(0))
#print(ciphertext)
plaintext=""
OrPos = 0
NewPos = 2  # the block size
while OrPos < len(ciphertext):
    Temp = " "
    ciphertext = "".join((ciphertext[:NewPos], Temp, ciphertext[NewPos:]))
    OrPos = OrPos + 3  # one more than the block size
    NewPos = NewPos + 3  # one more than the block size
ciphertext = ciphertext.split(" ")
for pair in ciphertext:
    try:
        row = int(pair[0]) - 1
        column = int(pair[1]) - 1
        plaintext += square[row][column]
    except:
        break

print(plaintext)
