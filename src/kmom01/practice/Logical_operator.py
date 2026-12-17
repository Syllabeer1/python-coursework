"""
# Datatypen bool har två olika värden True och False
# and är en logisk operator
"""

# användaren matar in ett tal och program ska avgöra om talet är utanför intervallet [40..80]
nr = int(input("Mata in ett heltal"))
# avgör om nr är utanför intervallet [40..80]
if nr < 40 or nr > 80:
    print("talet är utanföär intervallet")
else: print("Talet är inom intervallet!")
    