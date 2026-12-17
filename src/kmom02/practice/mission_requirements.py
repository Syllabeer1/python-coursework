"""
Skriv ett program efter en spelares namn och nivå.
Programmet ska avgöra om spelaren får avgöra ett uppdrag.
Kraven som ska vara uppfylda är att namnet är minst 3 tecken långt och att nivån är över 10
"""

name = input("Name: ")
level = int(input("Level: "))

if len(name) >= 3 and level >= 11:
   print("Välkommen till uppdraget!")   
else:
   print("Tyvärr, du uppfyller inte kraven för uppdraget")
