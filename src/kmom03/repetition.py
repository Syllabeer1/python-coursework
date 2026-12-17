import random
"""

Mata in två heltal så ska jag presentera dem i storleksordning. Tryck enter efter respektive tal.
34
65
ordningen är 34 65

"""

print("Mata in två heltal så ska jag presentera dem i storleksordning. Trck enter efter respektive tal")

tal1 = int(input("Tal1:"))
tal2 = int(input("Tal2:"))

order = 0

if tal1 > tal2:
    print(f"Ordningen är {tal1} och {tal2}")

else:
    print(f"Ordningen är {tal2} och {tal1}")


"""
Gör ett program som låter användaren mata in en sträng. Programmet ska bestämma antalet förekomster av bokstaven o.

"""

ord1 = input("Mata in en sträng med ord, programmet kommer sedan räkna ut hur gånger bokstaven o förekommer: ")
counter = 0

for letter in ord1:
    if letter == "o":
        counter += 1

print(f"{counter} gånger förekommer o")


"""

Gör ett program som skriver ut multiplikationstabellen för ett heltal som användaren matar in.

Utöka programmet som skriver ut multiplikationstabellen så att användaren får svara på frågan om hen 
vill skriva ut ytterligare en tabell, vilket ska fortgå tills dess att användaren svara “nej”.

"""

heltal = int(input("Mata in ett heltal "))
multiplikationstal = 1
tabell = 9

for _ in range(tabell):
    produkt = multiplikationstal * heltal
    print(f"{multiplikationstal} * {heltal} = {produkt}")
    multiplikationstal += 1
    if multiplikationstal >= 10:
        break

while heltal != "nej":
    multiplikationstal = 1
    heltal = input("Vill du skriva in ett tal till? Ifall du inte så skriver du nej ")
    if heltal.isdigit():
        heltal = int(heltal)
    elif heltal == "nej":
        break  
    else:
        heltal = input("Inte nej och inte en siffra. försök igen") 
    
    for _ in range(tabell):
        produkt = multiplikationstal * heltal
        print(f"{multiplikationstal} * {heltal} = {produkt}")
        multiplikationstal += 1
        if multiplikationstal >= 10:
            break
"""

Gör ett program som låter användaren tävla mot “datorn” genom att välja ett tärningsvärde [1..6] 

och se om detta värde förkommer fler gånger än “datorns” valda tärningsvärde på 10 kast. Använd “konstant” 
som håller antalet 10.

Exempelvis:

"""
const = 10
dice_input = 0
dice_value = 0
rounds = 0
stop = False
user_score = 0
comp_score = 0


while not stop:
    dice_input = input("Vilket tärningvärde [1..6] satsar du på? Skriv exit om du vill avsluta vårt spel ")
    if dice_input == "exit":
        break

    while dice_input not in ["1", "2", "3", "4", "5", "6"]:
        dice_input = input("Inte en siffra mellan 1-6, prova igen ")
    
    comp_value = random.randint(1, 6)
    comp_value = str(comp_value)
    print(f"Jag satsar på {comp_value}") 

    allnumber = ""
    dice_value_counter = 0
    comp_counter = 0
    for _ in range(const):
        dice_value = random.randint(1, 6)
        print(dice_value, end= " ")
        allnumber = allnumber + str(dice_value)


    for i in range(len(allnumber)):
        if comp_value == allnumber[i]:
            comp_counter = comp_counter + 1
        if dice_input == allnumber[i]:
            dice_value_counter = dice_value_counter + 1
    if dice_value_counter > comp_counter:
        print("Du hade tur, grattis!")
        user_score = user_score + 5
    elif dice_value_counter < comp_counter:
        print("haha, jag vann. Glöm inte att du är sämst :))))")
        comp_score = comp_score + 5
    else:
        print("det blev lika, vi kör väl igen?")

    rounds = rounds + 1

print(f"Det blev {rounds} rundor och du fick {user_score} poäng och jag, datorn, fick {comp_score} poäng")

"""

Skriv ett program som avgör om en spelare har tillräckligt med guldmynt eller ej.
Programmet ska fråga hur många skatter som hittats och läsa in hur mycket guld varje skatt innehåller. 
Slutligen presenteras hur mycket guld det är total. Om det är minst 100 guld ska “Du är rik” 
skrivas ut och annars ska “Du behöver mer guld” skrivas ut.

"""

antal_skatter = int(input("Hur många skatter hittade du? "))

totalt_guld = 0

for _ in range(antal_skatter):
    guld = int(input("Hur mycket guld innehöll skatten? "))
    totalt_guld += guld

print("Totalt guld:", totalt_guld)

if totalt_guld >= 100:
    print("Du är rik")
else:
    print("Du behöver mer guld")
    



