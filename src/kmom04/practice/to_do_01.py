"""

1. Skapa en lista med namnen "Pelle", "Lisa", "Fia, "Hugo", "Jeppe"


"""

names = ["Pelle", "Lisa", "Fia", "Hugo", "Jeppe"]
"""

2. Presentera ett namn på ett visst index

"""
print(names[2])

"""

3. Presentera längden

"""

print(f"Längden på listan är: {len(names)}")

"""
4. Presentera hela listan

"""

print(names)

"""

5. Presentera ett namn i taget genom anv av for)


"""

for name in (names):
    print(name)

"""

6. Ersätt ett namn och skriv ut listan igen

"""

names[2] = "Gun"
print(names)

"""

7. Lägg till namn med append

"""

names.append("Frasse-Gunnar")
print(names)

"""

8. Lägg till ett namn på ett index med insert


"""

names.insert(4, "PetterBoi")
print(names)

"""
9. Ta reda på vilket index Gun finns på

"""

index = names.index("Gun")
print(f"Gun finns på index {index} i listan {names}")


"""

10. Bestäm index för ett namn som inte finns

"""

try:
    index = names.index("Poppi")
    print(f"Poppi finns på index {index} i listan {names}")
except ValueError:
    print(f"Poppi finns inte i listan {names}")

"""

11. Ta bort namnet Hugo

"""

names.remove("Hugo")
print(names)

"""
12. Ta bort ett namn givet index

"""

names.pop(0)
print(names)

"""

13. Sortera listan i avtagande ordning

"""

names.sort()
print(names)

"""
14. Vänd om listan

"""

names.reverse()
print(names)

"""
15. Enumerate med listan

"""


for i, item in enumerate(names):
    print(f"{i + 1}. {item}")

"""
16. Append med slicing

"""

nya_namn = ["Pongo", "Mongo"]
print(names)
names[0:0] = nya_namn
print(names)

names[len(names):] = nya_namn
print(names)


"""
17. Gör Lista till sträng (join)

"""
namesstr = ""
names_str = "\n".join(names)
for name in (names):
    namesstr += name + ", "
print(namesstr)

"""

18. Använd space som delimeter

"""

shopping_str = input("Vad ska vi handla?")
shopping_list = shopping_str.split(", ")
print(shopping_list)