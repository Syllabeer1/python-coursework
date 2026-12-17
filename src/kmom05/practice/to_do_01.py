"""
En spelare i ett äventyrsspel ska samla på olika föremål som t.ex.
Silvermynt, Guldmynt, Ädelsten, Diamant, Magisk ring
och vi behöver hålla reda på antalet av olika föremål efter hand som 
en spelare hittar föremålen.

"""

"""

1. Skapa ett tomt dictionary som ska användas för spelares föremål och dess antal

"""

game_items = {}

"""

2. Initialt får spelare 2 Silvermynt och 1 Magisk ring

"""

game_items["Silvermynt"] = 2
game_items["Magisk ring"] = 1
"""
3. Skriv ut dictionaryt

"""
print(game_items)
"""

4. Låt användaren in ett nytt föremål och antalet för detta föremål och
lägg in detta i game_items
Skriv därefter ut game_items


"""
item = input("Mata in föremålets namn: ") # Item är nyckeln
antalet = int(input("Hur många av föremålet har du fått? ")) # Amount är värdet

game_items[item] = antalet

print(game_items)
print("--------------------")


"""
5. Öka antalet Silvermynt med 5


"""

game_items["Silvermynt"] += 5

"""
6. Presentera endast föremålen

"""

for item in game_items.keys():
    print(item)

print("--------------------")

"""
7. Presentera föremål och antal radvis

"""

for item, amount in game_items.items():
    print(f"{item} har {amount} st")

print("--------------------")

"""

8. Skriv ut föremålen i sorterad ordning


"""

items_sorted = sorted(game_items.keys())
print(items_sorted)


print("--------------------")
"""
9. Skriv ut föremålen tillsammans med antalet sorterad på förmålen

"""

for item in items_sorted:
    print(f"{item} har {game_items[item]} st")


print("--------------------")

"""

10. Skriv ut innehållet från items ()

"""

print(game_items.items())
