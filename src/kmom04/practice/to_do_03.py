"""

1. Skapa listna first med 44, 66, 77 och second med 22, 33


"""

first = [44, 66, 77]
second = [22, 33]


"""

2. Gör en tilldelning mellan first och second

"""

second = first # Båda variabler motsvarar samma lista
print(f"first: {first}")
print(f"second: {second}")


"""

3. Lägg till 88 i den lista som first refererar till

"""

first.append(88)
print(f"first: {first}")
print(f"second: {second}")



"""


Vad är det som sker vid tilldelningen egentligen?

--> Båda variablarna refererar till exakt samma lista.

"""

