#Adam and Jamie's ulitmate playfairerer
ciphertext = input("ciphertext: ")
ciphertext = ''.join(filter(str.isalnum, ciphertext))

def analyse(ciphertext): #by Adam
    

    #splits list into pairs for analysis, thanks Jake once again for the code for this
    OrPos=0
    NewPos=2 #the block size
    while OrPos<len(ciphertext):
        Temp=" "
        ciphertext = ''.join((ciphertext[:NewPos],Temp,ciphertext[NewPos:]))
        OrPos=OrPos+3 #one more than the block size
        NewPos=NewPos+3#one more than the block size

    cipherlist = ciphertext.split(" ")
    print(cipherlist)
    freqs = {}
    for item in cipherlist:
    
        num = cipherlist.count(item)
        freqs[item] = num

    newfreqs = {k: v for k, v in sorted(freqs.items(), key=lambda item: item[1],reverse=True)} # full googled this tbh, i didnt have a clue how to sort a dictionary
    print(newfreqs)


def decrypt(ciphertext): #by Jamie
    table = ["A","B","C","D","E","F","G","H","I","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

    key=input("key:")
    key = key.replace(" ", "")
    key = key.replace(",", "")
    key = key.replace("'", "")
    key = key.upper()
    for k in key:
        try:
            table.remove(k)
        except:
            k=k
    tempLen=len(table)
    for k in key:
        if k not in table:
            table.insert((len(table)-tempLen),k)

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
    print(plaintext)


#initialList = alphalist
#random.shuffle(initialList)
done = 0
while done == 0:

    option = int(input("1 for analysis, 2 for decryption: "))
    if option == 1:
        done = 1
        analyse(ciphertext)
    elif option == 2:
        done = 1
        decrypt(ciphertext)



 
