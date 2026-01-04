ciphertext = input("ciphetest: ")
order = input("enter the order, separated by commas")
orderlist = order.split(",")
length = len(orderlist)
ciphertext = ciphertext.replace(" ","")
plaintext = ''

#thanks Jake for the space adding code
OrPos=0
NewPos=len(orderlist) #the block size
while OrPos<2500:
 Temp=" "
 ciphertext = ''.join((ciphertext[:NewPos],Temp,ciphertext[NewPos:]))
 OrPos=OrPos+(len(orderlist) + 1) #one more than the block size
 NewPos=NewPos+(len(orderlist) + 1) #one more than the block size

ciphertext = ciphertext.split(" ")
for x in range(len(ciphertext)):
 temp = list(ciphertext[x])
 try:
    temp2 = [temp[int(i)-1] for i in orderlist]
 except:
   break #cheating
 temp3 = ''.join(temp2)
 plaintext+=temp3
plaintext = plaintext.replace(" ","")
print(plaintext)
