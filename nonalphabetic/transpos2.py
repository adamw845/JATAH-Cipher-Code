#inputs
ctext=input("input ciphertext - PLEASE USE THE SPACE ADDER TO SPACE IT OUT INTO THE BLOCKS TO BE REARRANGED: ")
clist = ctext.split()
order=input("input the transposition key. the format required is the order that letters from an encrypted block go in a decrypted block e.g. bmyea --> maybe is 25314: ")
order=list(order)
x=0
pstring=""
#rearranges the blocks one by one
for ntext in clist:
    nlist=list(ntext)
    for arrange in order:
    #cuts each letter from a block in the determined order, the try/except is to catch the last block if it's shorter
        try:
            pstring+=nlist[int(arrange)-1]
        except:
            x=x
    pstring+=" "
print(pstring)
