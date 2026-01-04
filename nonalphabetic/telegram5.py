#turns out both / and \ break this program so input as /=1, |=|, \=3 with ctrl-h docs or similar
teletext=input("text here")
telelist=teletext.split()
outlist=""
for loops in range(len(telelist)):
  teluse=telelist.pop(0)
  if teluse == "1|||3":
    transuse="A"
  elif teluse == "1||3|":
    transuse="B"
  elif teluse == "|1||3":
    transuse="D"
  elif teluse == "1|3||":
    transuse="E"
  elif teluse == "|1|3|":
    transuse="F"
  elif teluse == "||1|3":
    transuse="G"
  elif teluse == "13|||":
    transuse="H"
  elif teluse == "|13||":
    transuse="I"
  elif teluse == "||13|":
    transuse="K"
  elif teluse == "|||13":
    transuse="L"
  elif teluse == "31|||":
    transuse="M"
  elif teluse == "|31||":
    transuse="N"
  elif teluse == "||31|":
    transuse="O"
  elif teluse == "|||31":
    transuse="P"
  elif teluse == "3|1||":
    transuse="R"
  elif teluse == "|3|1|":
    transuse="S"
  elif teluse == "||3|1":
    transuse="T"
  elif teluse == "3||1|":
    transuse="V"
  elif teluse == "|3||1":
    transuse="W"
  elif teluse == "3|||1":
    transuse="Y"
  else:
    transuse="x"
  outlist=outlist+transuse
print(outlist)
