ciphertext = input("ciphertext: ")
ciphertext = ''.join(filter(str.isalnum, ciphertext)) #filters out all spaces and punctuation


plainsquare1 = [['A','B','C','D','E'],['F','G','H','I','K'],['L','M','N','O','P'],['Q','R','S','T','U'],['V','W','X','Y','Z']]
plainsquare2 = [['A','B','C','D','E'],['F','G','H','I','K'],['L','M','N','O','P'],['Q','R','S','T','U'],['V','W','X','Y','Z']]
plaintext = ''
alpha = list('ABCDEFGHIKLMNOPQRSTUVWXYZ')

key1 = list(input("first key: ").upper())#take the first key and convert it to a list which will go at the start of the ciphersquare
ciphersquare1 = []#
for x in key1:
    if x not in ciphersquare1:
        ciphersquare1.append(x)
for letter in alpha:
    if letter not in ciphersquare1:
        ciphersquare1.append(letter)

key2 = list(input("second key: ").upper())#take the second key and convert it to a list which will go at the start of the ciphersquare
ciphersquare2 = []
for x in key2:
    if x not in ciphersquare2:
        ciphersquare2.append(x)

for letter in alpha:
    if letter not in ciphersquare2:
        ciphersquare2.append(letter)

newciphsquare1 = []
newciphsquare2 = []
for n in range(0,25,5):
    newciphsquare1.append(ciphersquare1[n:n+5])
    newciphsquare2.append(ciphersquare2[n:n+5])
ciphersquare1 = newciphsquare1
ciphersquare2 = newciphsquare2




# Source - https://stackoverflow.com/a
# Posted by Mark Byers
# Retrieved 2026-01-01, License - CC BY-SA 3.0

def index_2d(mylist, v):
    for i, x in enumerate(mylist):
        if v in x:
            return i, x.index(v)
 

#splits list into pairs for analysis, thanks Jake once again for the code for this
OrPos=0
NewPos=2 #the block size
while OrPos<len(ciphertext):
    Temp=" "
    ciphertext = ''.join((ciphertext[:NewPos],Temp,ciphertext[NewPos:]))
    OrPos=OrPos+3 #one more than the block size
    NewPos=NewPos+3#one more than the block size

cipherlist = ciphertext.split(" ")
for item in cipherlist:
    try:
        pair1 = item[0] #the ciphertext is split into groups of 4 characters (2 cards so this splits them into the individual cards)
        pair2 = item[1]
        row1, column1 = index_2d(ciphersquare1,pair1) #uses the function I found to get and return the 2d indexes of the cards in the grids
        row2, column2 = index_2d(ciphersquare2,pair2)
        letter1 = plainsquare1[row2][column1] #uses the coordinates previously found to append the correct letters to the plaintext
        letter2 = plainsquare2[row1][column2]
        toAdd = letter2 + letter1
        plaintext += toAdd
    except:
        break



print(plaintext)
