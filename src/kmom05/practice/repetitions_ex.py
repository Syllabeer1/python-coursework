import random

"""
Vad vet vi om listor?

- sekvens/följd av element
- Indexering med början på 0
- []
- Dynamisk
- Bestämma längden med len

for <elem> in <listan>:
    <do something>

for <index>, <elem> in enumerate(<listan>) 
    <do something>

(om man vill ha indexering i en lista samt alla element i en lista använder man enumerate)



"""



"""

1. Skapa en tom lista som har variabelnamnet toss_values


"""

toss_values = []

"""

2. Låt användaren mata in antalet sidor på en tärning och antalet kast som ska genomföras
med en sådan tärning

"""
nr_of_faces = int(input("Antalet sidor på tärningen: "))
nr_of_tosses = int(input("Skriv in antalet kast: "))

"""
Genomför kasten och placera resultaten i tur och ordining i listan toss_values

"""

for _ in range(nr_of_tosses):
    toss_result = random.randint(1, nr_of_faces)
    toss_values.append(toss_result)

"""
4. presentera resultatet i listan
"""

print(toss_values)

"""
5. Bestäm och presentera frekvensen för varje tärningsvärde, dvs räkna antalet förekomster 
av resp tärningsvärde, hur ska vi hantera det?

"""

freq_dice_values = [0]*(nr_of_faces + 1) # En lista med index 1 t.om nr_of_faces, även om index 0 men den används ej

for dice_value in toss_values:
    freq_dice_values[dice_value] += 1




