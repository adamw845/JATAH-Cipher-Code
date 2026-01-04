choice=1
if choice == 1:
  threed_array = [[["A","B","C"],["D","E","F"],["G","H","I"]],[["J","K","L"],["M","N","O"],["P","Q","R"]],[["S","T","U"],["V","W","X"],["Y","Z","_"]]]
  
  #making the empty list
  outlist=[]
  #get the inputs and format them
  #important! use google docs ctrl-h or the like to replace \ with b! \ breaks python
  xcoord=input("x: ")
  ycoord=input("y: ")
  zcoord=input("z: ")
  xcoord=xcoord.replace(" ", "")
  ycoord=ycoord.replace(" ", "")
  zcoord=zcoord.replace(" ", "")
  xcoord=xcoord.replace("/","1")
  xcoord=xcoord.replace("|","2")
  xcoord=xcoord.replace("b","3")
  ycoord=ycoord.replace("/","1")
  ycoord=ycoord.replace("|","2")
  ycoord=ycoord.replace("b","3")
  zcoord=zcoord.replace("/","1")
  zcoord=zcoord.replace("|","2")
  zcoord=zcoord.replace("b","3")
  xlist=list(xcoord)
  ylist=list(ycoord)
  zlist=list(zcoord)
  for loops in range (0, len(xlist)):
    x=int(xlist[loops])
    y=int(ylist[loops])
    z=int(zlist[loops])
    output=threed_array[z-1][y-1][x-1]
    outlist.append(output)
  #output
  print(''.join(outlist))
