"""
while <villkor>:
    pythonsatser som utförs om villkoret är sant
    #sedan kontrolleras villkoret igen

"""

"""

1A. Skriv ut heltalen 1 till 5, en rad i taget

"""

count = (1)

while count < 6:
    print(count)
    count += 1

"""
1B. Skriv ut "Hepp!" istället för talen 1 till 5

"""
count = (1)

while count < 6:
    print("Hepp!")
    count += 1

"""
1C. Låt användaren mata in antalet som ska skrivas ut

"""
count = (1)
antal = int(input("Hej! hur stort antal ska vi räkna up till?"))

while count <= antal:
    print(count)
    count += 1

"""
1D. Se till att alla "Hepp!" presenteras på samma rad

"""
result = ""
count = (1)
antal = int(input("Hej! hur stort antal ska vi räkna up till?"))

while count <= antal:
    result = result + "Hepp" # alternativt resultat +=
    count += 1   
print (result) 

"""
2. Låt användaren mata in heltal som summmeras tills dess att användaren mata in 0

"""

number = int(input("Hej, mata in heltal!" ))
total_sum = number
while number != 0:
    number = int(input("mata in ett heltal till, tack: "))
    total_sum = number + total_sum

print(f"Summan av talen blir {total_sum}")

"""
3. Fixa menyn från förra veckan så att den presenteras igen så länge användaren 
inte väljer att avsluta (filen meny.py)

"""


    


