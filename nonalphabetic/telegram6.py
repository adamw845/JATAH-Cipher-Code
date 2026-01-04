#turns out both / and \ break this program so input as /=1, |=|, \=3 with ctrl-h docs or similar
teletext=input("text here")
telelist=teletext.split()
outlist=""
for loops in range(len(telelist)):
  teluse=telelist.pop(0)
  if teluse == "1||||3":
    transuse="A"
  elif teluse == "1|||3|":
    transuse="B"
  elif teluse == "|1|||3":
    transuse="C"
  elif teluse == "1||3||":
    transuse="D"
  elif teluse == "|1||3|":
    transuse="E"
  elif teluse == "||1||3":
    transuse="F"
  elif teluse == "1|3|||":
    transuse="G"
  elif teluse == "|1|3||":
    transuse="H"
  elif teluse == "||1|3|":
    transuse="I"
  elif teluse == "|||1|3":
    transuse="J"
  elif teluse == "13||||":
    transuse="K"
  elif teluse == "|13|||":
    transuse="L"
  elif teluse == "||13||":
    transuse="M"
  elif teluse == "|||13|":
    transuse="N"
  elif teluse == "||||13":
    transuse="O"
  elif teluse == "31||||":
    transuse="P"
  elif teluse == "|31|||":
    transuse="Q"
  elif teluse == "||31||":
    transuse="R"
  elif teluse == "|||31|":
    transuse="S"
  elif teluse == "||||31":
    transuse="T"
  elif teluse == "3|1|||":
    transuse="U"
  elif teluse == "|3|1||":
    transuse="V"
  elif teluse == "||3|1|":
    transuse="W"
  elif teluse == "|||3|1":
    transuse="X"
  elif teluse == "3||1||":
    transuse="Y"
  elif teluse == "|3||1|":
    transuse="Z"
  else:
    transuse="x"
  outlist=outlist+transuse
print(outlist)
