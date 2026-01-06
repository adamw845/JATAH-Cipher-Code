'''
to swap the letters and numbers, swap uselet and usenum on line 16
to add a keyword you need to manually edit alpha
'''

choice=int(input("1 for decoding, 2 for encoding, 3 for analysis: "))

#decode
if choice == 1:
  key = list(input("first key: ").upper())#take the first key and convert it to a list which will go at the start of the ciphersquare
  alpha = []#
  alphabet = list('ABCEDFGHIKLMNOPQRSTUVWXYZ')
  for x in key:
      if x not in alpha:
          alpha.append(x)
  for letter in alphabet:
      if letter not in alpha:
          alpha.append(letter)
  
  
  #making the empty list
  outlist=[]
  #get the inputs and format them
  let=input("letters: ")
  num=input("numbers: ")
  let=let.replace(" ", "")
  num=num.replace(" ", "")
  letlist=list(let)
  numlist=list(num)
  for loops in range (0, len(letlist)):
    #translates the letter and number to a set of array coords
    uselet=(ord(letlist.pop(0)))-97
    usenum=int((numlist.pop(0)))-1
    output=alpha[uselet][usenum]
    outlist.append(output)
  #output
  print(''.join(outlist))



#encode
if choice == 2:
  alpha2 = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y", "Z"]

  #making the empty lists
  outletlist=[]
  outnumlist=[]
  #gets the plaintext and formats it as a list
  plain=input("plaintext: ")
  plain=plain.upper()
  plain=plain.replace(" ", "")
  print(plain)
  plist=list(plain)
  #inverting the other thing
  for loops in range (0, len(plist)):
    usepln=plist.pop(0)
    untran=alpha2.index(usepln)
    #accounting for that pesky J, and for the 0 weirdness inherent in lists
    if untran<9:
      untran+=1
    #I don't know how to do 2D array indexes so you get this, err...    thing instead
    if 0<untran<=5:
      outlet="a"
    if 5<untran<=10:
      outlet="b"
    if 10<untran<=15:
      outlet="c"
    if 15<untran<=20:
      outlet="d"
    if 20<untran<=25:
      outlet="e"
    #and now for the numbers
    numlet=str((untran%5)+1)
    if numlet==0:
      numlet=5
    outletlist.append(outlet)
    outnumlist.append(numlet)
    #I am aware that 'numlet' should be 'outnum' bet can't be bothered to change it now
  #output
  print(''.join(outletlist))
  print(''.join(outnumlist))



#frequency analysis
if choice == 3:
  #make the lists
  outkey=["a1","a2","a3","a4","a5","b1","b2","b3","b4","b5","c1","c2","c3","c4","c5","d1","d2","d3","d4","d5","e1","e2","e3","e4","e5"]
  outcount=[]
  for loopy in range (0,25):
    outcount.append(0)
  #get inputs
  let=input("letters: ")
  num=input("numbers: ")
  let=let.replace(" ", "")
  num=num.replace(" ", "")
  letlist=list(let)
  numlist=list(num)
  #analyse inputs
  for loops in range (0, len(letlist)):
    uselet=((ord(letlist.pop(0)))-97)*5
    usenum=int((numlist.pop(0)))-1
    locate=usenum+uselet
    outcount[locate]+=1
  #print analysis
  for p in range (0,25):
    print(outkey[p],":", outcount[p])
  
