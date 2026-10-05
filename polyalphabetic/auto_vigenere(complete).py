#ultimate vigenere decryptor - jamie

#credits to jake for this bit, except he thinks i made it idk
def findIndex(cyph):
    ioc=0
    cyph=cyph.lower()
    cyph=cyph.replace(" ", "")
    cyph=cyph.replace("\n", "")
    length=len(cyph)
    iob=length*(length-1)
    for loops in range (0,26):
        cha=chr(loops+97)
        num=cyph.count(cha)
        ioa=num*(num-1)
        io=ioa/iob
        ioc+=io
    return ioc

#credits to jake for this
def vignereDecrypt(Cipher,Key):
  X=0
  CipherCounter=-1
  Encrypted=""
  Key=Key.lower()
  Cipher=Cipher.lower()
  Cipher = Cipher.replace(" ", "")
  CipherLen=len(Cipher)
  KeyLen=len(Key)
  LoopNum=CipherLen//KeyLen
  
  while LoopNum >= X:
    for i in range(KeyLen):
      CipherCounter=CipherCounter+1
      try:
        CipherLetter=Cipher[CipherCounter]
        CipherLetter=ord(CipherLetter)
        KeyLetter=Key[i]
        KeyLetter=ord(KeyLetter)
        KeyNumber=KeyLetter-65
        FinalLetter=CipherLetter-KeyNumber
        if FinalLetter<=64:
          FinalLetter=FinalLetter+26
        FinalLetter=chr(FinalLetter)
        FinalLetter.lower()
        Encrypted=Encrypted+FinalLetter
      except:
        X=X
    X=X+1
  print(Encrypted)

#didnt actually need this in the end but its useful to have around
def stringList(inp):
    outp=""
    for x in inp:
        outp+=x
    return outp

def letterLeftShift(inletter,distance):
    letterValues=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    location=letterValues.index(inletter)
    location-=distance
    if location<0:
        location+=26
    return letterValues[location]

def letterRightShift(inletter,distance):
    letterValues=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    location=letterValues.index(inletter)
    location+=distance
    if location>25:
        location-=26
    return letterValues[location]

#inputs
ctext=input("enter the ciphertext: ")
ctext=ctext.lower()
ctext=ctext.replace(" ", "")
ctext=ctext.replace("\n", "")
vigenereFeaturesEnabled=True

#finds ioc of the ciphertext
ioc=findIndex(ctext)

#if you're running the complicated version, this will find the most likely keyword length
if vigenereFeaturesEnabled==True:
    #input (sets checkUntil to ten if skipped)
    checkUntil=""
    if checkUntil=="":
        checkUntil=8
    checkUntil=int(checkUntil)
    #starts both the list of iocs and a copy ill need later
    averageioclist=[ioc]
    avioccopy=[ioc]
    #checks each length from 2 to n
    clist=list(ctext)
    for checkUpTo in range(2,checkUntil+1):
        totalioc=0
        #checks each coset for that length (look it up if you dont know what it means)
        for checkLoop in range(checkUpTo):
            coset=""
            #assembles the coset from the right values in the list
            for location in range(len(clist)):
                if (location+checkLoop)%checkUpTo==0:
                    coset+=clist[location]
            #finds the ioc of the coset
            totalioc+=findIndex(coset)
        #averages all coset iocs of that length and adds them to both ioc lists
        averageioclist.append(totalioc/checkUpTo)
        avioccopy.append(totalioc/checkUpTo)

    #determines the highest ioc and the associated length
    avioccopy.sort()
    likelihoodOrder=""
    #checks each ioc highest to lowest and indexes it
    for compareLoop in range(len(averageioclist)):
        #formatting for the output
        if compareLoop != 0:
            likelihoodOrder+=", "
        highestleft=avioccopy.pop(-1)
        likelihoodOrder+=str((averageioclist.index(highestleft))+1)

keywordLength=int(likelihoodOrder[0])
freqValues=[0.082,0.014,0.028,0.038,0.131,0.029,0.02,0.053,0.064,0.001,0.004,0.034,0.025,0.071,0.08,0.02,0.001,0.068,0.061,0.105,0.025,0.009,0.015,0.002,0.020,0.001]
letterValues=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
totalOrder=[]

clist=list(ctext)
for coLoop in range(keywordLength):
    coset=""
    for location in range(len(clist)):
        if (location-coLoop)%keywordLength==0:
            coset+=clist[location]
    
    summationList=[]
    sumListCopy=[]
    for letterCheck in letterValues:
        summation=0
        count=0
        for freqSummation in letterValues:
            freq=0
            for check in coset:
                if check==freqSummation:
                    freq+=1
            fi=freqValues[count]
            count+=1
            freq=freq/len(coset)
            summation+=((freq-fi)*(freq-fi))/fi
        #this does not actually give you the correct answer (i think), but it's close enough
        summationList.append(summation)
        sumListCopy.append(summation)
        colist=list(coset)
        coset=""
        for shiftLoop in colist:
            coset+=letterLeftShift(shiftLoop,1)

    sumListCopy.sort()
    likelihoodOrder=[]
    #checks each ioc highest to lowest and indexes it
    for compareLoop in range(len(sumListCopy)):
        #formatting for the output
        if compareLoop != 0:
            likelihoodOrder
        lowestleft=sumListCopy.pop(0)
        likelihoodOrder.append(letterValues[summationList.index(lowestleft)])
    totalOrder.append(likelihoodOrder)

Key=""
for printLoop in range(keywordLength):
    Key+=totalOrder[printLoop][0]

vignereDecrypt(ctext,Key)
