CipherText=input('Cipher: ').lower()
CipherText=CipherText.replace(" ", "")
for char in CipherText:
    if char.isalnum():
        CipherText += char
length=len(CipherText)
shift=1
List=[CipherText]
STOP=0
CipherCounter=-1
Text=''
maxChar = ''
maxCount = 0
for char in set(CipherText):
    count = CipherText.count(char)
    if count > maxCount:
        maxCount = count
        maxChar = char
KeyLetter=ord(maxChar)
if KeyLetter<101:
  shift=101-KeyLetter
elif KeyLetter>101:
  shift=127-KeyLetter

for i in range (length):
  Encrypted=''
  CipherCounter=CipherCounter+1
  Letter=CipherText[CipherCounter]
  Letter=ord(Letter)
  FinalLetter=Letter+shift
  if FinalLetter >= 123:
    FinalLetter=FinalLetter-26
  FinalLetter=chr(FinalLetter)
  Encrypted=Encrypted+FinalLetter
  Text=Text+Encrypted
print(Text)
