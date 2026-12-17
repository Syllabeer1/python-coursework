"""
Användaren matar in en text och ett tecken.
Programmet ska presentera på vilka index tecknet finns i texten

"""
 
text = input("Mata in text") # kalle anka lol
character = input("Mata in tecknet") # 1
# resultat
result = ""
for index, letter in enumerate(text):
    if character == letter:
        result += str(index) + ", "
print(result[:-2])        


