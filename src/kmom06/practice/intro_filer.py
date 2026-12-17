"""

Utskrift till terminalen --> print()
Inmatning från tangentbordet --> input()

"""

print("hello!")


"""
Det finns redan en koppling mellan programmet och terminalen. Kallas ström (stream).
Kan tänka att det är som ett rör, en slang, där tecken för tecken fylls på
print("Hello!)

        |!|
        |o|
        |l|
        |l|
        |e|
        |H|
terminalfönstret

"""
name = input("Namn: ")
print(name)

"""
Vi kan fixa motsvarande koppling (skapa en ström) från programmet till fil

Ex 1:

"""

file = open("test01.txt", "w") # Koppla en ström för skrivning till filen text01.txt
file.write("Mitt namn är Kasper RAAAAAAAWR")
file.close()

"""
Ex 2.

"""

with open("test02.txt", "a") as file: #Detta filsättet rekommenderas.
    file.write("Jag heter även Rikardfafafafafafa ds")


"""
På motsvarande sätt kan vi koppla från till programmet

"""

with open("test02.txt", "r") as file:
    text = file.read()

print(text)

     

