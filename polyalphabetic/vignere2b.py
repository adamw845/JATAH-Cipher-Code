#this may or may not guess the keyword successfully, good luck
#also im writing this at the start of coding it, if you manage this future me then well done
#thanks, me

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

ctext=input("ciphertext: ")
ctext=ctext.lower()
ctext=ctext.replace(" ", "")
ctext=ctext.replace("\n", "")
keywordLength=int(input("how long is the estimated length of the keyword: "))
freqValues=[0.082,0.014,0.028,0.038,0.131,0.029,0.02,0.053,0.064,0.001,0.004,0.034,0.025,0.071,0.08,0.02,0.001,0.068,0.061,0.105,0.025,0.009,0.015,0.002,0.020,0.001]
letterValues=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
totalOrder=[]

clist=list(ctext)
#loops for each letter of the keyword to check
for coLoop in range(keywordLength):
    coset=""
    for location in range(len(clist)):
        if (location-coLoop)%keywordLength==0:
            coset+=clist[location]
    
    summationList=[]
    sumListCopy=[]
    #loops for each caesar shift of the coset
    for letterCheck in letterValues:
        summation=0
        count=0
        #loops for each letter of the alphabet to compare with
        for freqSummation in letterValues:
            freq=0
            #loops for each letter of the coset to compare with the above letter
            for check in coset:
                if check==freqSummation:
                    freq+=1
            fi=freqValues[count]
            count+=1
            freq=freq/len(coset)
        #runs the chi squared formula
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
    #orders the values from lowest to highest and uses this to determine the most likely letters in each place of the keyword
    for compareLoop in range(len(sumListCopy)):
        if compareLoop != 0:
            likelihoodOrder
        lowestleft=sumListCopy.pop(0)
        likelihoodOrder.append(letterValues[summationList.index(lowestleft)])
    totalOrder.append(likelihoodOrder)

#print the grid of keyword doom!
print("   Most likely letter ---------------------------------------------------------> Least likely letter")
for printLoop in range(keywordLength):
    print(str(printLoop+1)+":", end=" ")
    for innerprintLoop in range(26):
        print(totalOrder[printLoop][innerprintLoop]+", ", end=" ")
    print(" ")
