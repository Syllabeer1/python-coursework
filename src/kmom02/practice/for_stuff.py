# syntax
"""
for <variabel> in sekvens: ## sekvens kan t.ex fås genom range(startvärde, slutvärde, steg)
pythonsatser som utförs en gång för varje värde i sekvensen

"""

"""
1. Skriv ut Hepp! 6 gånger

"""
for nr in range(1,6):
    print("Hepp!")

"""
2. Låt användaren mata in två heltal och summera alla tal mellan de 
båda inmatade talen

"""

number1 = int(input("Mata in tal 1, tack! "))
number2 = int(input("Mata in tal 2, tack! "))
total_sum = 0

for nr in range(number1, number2+1):
    total_sum += nr
print(total_sum)

"""
3. Presentera vart tredje tal 10 gånger från och med ett tal 
som användaren matar in

"""

number1 = int(input("Mata in tal 1, tack! "))
number2 = int(input("Mata in tal 2, tack! "))
total_sum = 0

for nr in range(number1, number2+3):
    total_sum += nr
print(total_sum)


"""



"""