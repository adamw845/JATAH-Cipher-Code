def ioc(ciphertext,length):
 ioc = 0
 for x in range(26):
  letter = chr(x+97)
  lettercount = ciphertext.count(letter)
  io1 = lettercount * (lettercount-1)
  io2 = length * (length-1)
  ioc += io1 / io2
 return ioc

ciphertext = input("enter the ciphertext: ").lower()
ciphertext = ''.join(filter(str.isalnum, ciphertext))
iocoftext = ioc(ciphertext, len(ciphertext))
print(f"the ioc of the text is {iocoftext}")
