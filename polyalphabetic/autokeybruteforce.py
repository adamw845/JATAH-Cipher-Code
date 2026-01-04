#not sure why ¨s appear, or other characters - ignore them if they do
#enter the ciphertext in the lime below
ctxt=list("".lower())
key=""
keytest=input("bruteforce key here")
for keyloop in range(-1,round((len(ctxt))/(len(keytest)))):
  key+=keytest
key=list(key)
for dotloop in range(len(keytest)):
  outcome=""
  for y in range(dotloop):
    outcome+="x"
  for bruteloop in range(len(ctxt)):
    uselet=(ord(ctxt[bruteloop]))-97
    useky=(ord(key[bruteloop]))-97
    outlet=uselet-useky
    if outlet<0:
      outlet+=26
    letterform=chr(outlet+97)
    outcome+=letterform.upper()
    if round((bruteloop-dotloop+1-(len(keytest)))/(len(keytest)))==(bruteloop-dotloop+1-(len(keytest)))/(len(keytest)):
      outcome+=" "
  print(outcome)
  newkey=["."]
  for x in range(len(key)):
    newkey.append(key[x])
  key=newkey
  print()
  print()
  print()
