ctext=input("enter the ciphertext: ")
ctext=ctext.lower()
ctext=ctext.replace(" ", "")
ctext=ctext.replace("\n", "")
if input("do you want to enable vigenere cracking help features? 1 for yes, 2 for no: ") == "1":
    vigenereFeaturesEnabled=True
else:
    vigenereFeaturesEnabled=False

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

def stringList(inp):
    outp=""
    for x in inp:
        outp+=x
    return outp

ioc=findIndex(ctext)
print("the index of coincidence of the text is", ioc)

if vigenereFeaturesEnabled==True:
    averageioclist=[ioc]
    avioccopy=[ioc]
    for checkUpTo in range(2,10):
        clist=list(ctext)
        totalioc=0
        for checkLoop in range(checkUpTo):
            coset=""
            for location in range(len(clist)):
                if (location+checkLoop)%checkUpTo==0:
                    coset+=clist[location]
            totalioc+=findIndex(coset)
        averageioclist.append(totalioc/checkUpTo)
        avioccopy.append(totalioc/checkUpTo)

    avioccopy.sort()
    likelihoodOrder=""
    for compareLoop in range(len(averageioclist)):
        if compareLoop != 0:
            likelihoodOrder+=", "
        highestleft=avioccopy.pop(-1)
        likelihoodOrder+=str((averageioclist.index(highestleft))+1)
    print("The possible lengths of keyword in order from most to least likely are:", likelihoodOrder)
    print(averageioclist)
