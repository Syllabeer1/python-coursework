s1 = "bth u rock"
s2 = "i rule bth"
if len(s1) == len(s2):
   for char1 in s1:
       for char2 in s2:
           if char1 == char2:
               print("common letter")
               break