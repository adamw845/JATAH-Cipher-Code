#Adds spaces at set intervals, set OrPos< how long the text is.
def spaceadderer():
  OrPos=0
  NewPos=7
  CODE=input("enter text:")
  while OrPos<2500:
   Temp=" "
   CODE = ''.join((CODE[:NewPos],Temp,CODE[NewPos:]))
   OrPos=OrPos+8
   NewPos=NewPos+8
  print(CODE)


#Removes spacing
def spaceremoverer():
  s=input("enter text:")
  s = s.replace(" ", "")
  print(s)


'''#Transposition - Set while OrPos < how long the text is, OrPos is the index you want to change, TempPos is OrPos+1 and NewPos is the index you want to move it to.
def transpos():
  OrPos=4
  TempPos=5
  NewPos=3
  CODE=input(":")
  while OrPos<2620:
   Temp=CODE[OrPos]
   CODE = ''.join((CODE[:NewPos],Temp,CODE[NewPos:]))
   TEMPLIST = list(CODE)
   TEMPLIST.pop(TempPos)
   CODE = "".join(TEMPLIST)
   OrPos=OrPos+6
   TempPos=TempPos+6
   NewPos=NewPos+6 
  print(CODE)'''


#VIGNERE ENCRYPTER - MAKE THE LENGTH OF THE MESSAGE WITHOUT SPACES A MULTIPLE OF THE KEYWORD LENGTH
def vignereEncrypt():
  X=0
  CipherCounter=-1
  Encrypted=""
  Cipher=input("Plaintext:").upper()
  Key=input("Key:").upper()
  Cipher = Cipher.replace(" ", "")
  Cipher = Cipher.replace(",", "")
  Cipher = Cipher.replace("'", "")
  CipherLen=len(Cipher)
  KeyLen=len(Key)
  LoopNum=CipherLen//KeyLen
  
  while LoopNum > X:
    for i in range(KeyLen):
      CipherCounter=CipherCounter+1
      CipherLetter=Cipher[CipherCounter]
      CipherLetter=ord(CipherLetter)
      KeyLetter=Key[i]
      KeyLetter=ord(KeyLetter)
      KeyNumber=KeyLetter-65
      FinalLetter=KeyNumber+CipherLetter
      if FinalLetter>=91:
        FinalLetter=FinalLetter-26
      FinalLetter=chr(FinalLetter)
      Encrypted=Encrypted+FinalLetter
    X=X+1
  print(Encrypted)


#VIGNERE DECRYPTER - PLEASE BE AWARE, YOU HAVE TO DECRYPT THE LAST FEW LETTERS AND ADD THEM ON. IT WILL ALSO REMOVE SPACES.
def vignereDecrypt():
  X=0
  CipherCounter=-1
  Encrypted=""
  Key=input("Key:").lower()
  Cipher=input("Ciphertext:").lower()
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

#REMEMBER TO ADD THE LAST FEW LETTERS



choice = input("1: vignere decrypt, 2: vignere encrypt, 3: transposition (borked), 4: space remover, 5: space adder ")
try:
  choice = int(choice)
  if choice == 1:
   vignereDecrypt()
  elif choice == 2:
    vignereEncrypt()
  elif choice == 4:
    spaceremoverer()
  elif choice == 5:
    spaceadderer()
except ValueError:
    print("enter a number you idoit")


'''elif choice == 3:  
transpos()'''
