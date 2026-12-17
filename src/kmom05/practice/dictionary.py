# Metoden för dictionary, Absolut! Här är de viktigaste metoderna för dict (dictionary) i Python:

#Metod	Vad den gör	Exempel
#clear()	Tar bort alla nycklar och värden	d.clear()
#copy()	Skapar en kopia av dictionaryn	d.copy()
#fromkeys()	Skapar en dictionary från en lista med nycklar	dict.fromkeys(["a", "b"], 0)
#get()	Hämtar ett värde utan att ge KeyError om nyckeln saknas	d.get("namn")
#items()	Returnerar nyckel + värde	d.items()
#keys()	Returnerar alla nycklar	d.keys()
#pop()	Tar bort en nyckel och returnerar dess värde	d.pop("namn")
#popitem()	Tar bort och returnerar det senast tillagda paret	d.popitem()
#setdefault()	Hämtar värdet eller skapar nyckeln om den saknas	d.setdefault("ålder", 20)
#update()	Lägger till eller uppdaterar nycklar	d.update({"ålder": 25})
#values()	Returnerar alla värden	d.values()

 #for key in capitals.keys():
  #   print(key)

shopping_list = {

    "Grädde": 80,
    "Köttfärs": 1,
    "Krossade tomater": 25,
    "Gul lök": 40,
}

shopping_list["Gul lök"] += 55

print(shopping_list)

print("--------------------------------")

for key, value in shopping_list.items(): #Skriver ut alla nycklar samt värden på dessa
    print(key, value)

print("-----------------------------------")

for key in sorted(shopping_list.keys()): # Sortering på nycklar (användbart!)
    print(key, shopping_list[key])


print("-----------------------------------")


print(shopping_list.items())
# skriver ut: dict_items([('köttfärs', 20), ('grädde', 80), ('krossade tomater', 33), ('gul lök', 42)])
print(list(shopping_list.items())[0])
# skriver ut: ('köttfärs', 20))
print(list(shopping_list.items())[0][0])
# skriver ut: 'köttfärs'

print("-----------------------------------")


from operator import itemgetter # Denna operation sorterar nycklar och värden i fallande ordning. Ändra reverse till False om du vill ha stigande!

shopping_list2 = shopping_list.items()
shopping_list_sorted_on_values = sorted(shopping_list2, key=itemgetter(1), reverse=True)
for key, value in shopping_list_sorted_on_values:
    print(key, value)


print("-----------------------------------")

shopping_list_deluxe =  {
    "köttfärs" : { "stock" : 20, "price" : 50 },
    "grädde" : { "stock" : 80, "price" : 20 },
    "krossade tomater": { "stock" : 33, "price" : 10 },
    "gul lök" : { "stock" : 42, "price" : 5 }

}

for key in sorted(shopping_list_deluxe):
    print(key, shopping_list_deluxe[key]["price"])
# skriver ut:
# grädde 20
# gul lök 5
# krossade tomater 10
# köttfärs 50

"""
Ibland vill man ha en sekvens av data som inte ska eller kan ändras. I Python använder man tupler (tuples på engelska) för att åstadkomma detta.
Tupler är en sekvens av data som kan vara av olika typer och vi skapar en tupel med hjälp av (). Tupler kan inte ändras men vi kan hämta ut data med hjälp av index för data med samma notation ([index]) som för en lista.
I vårt lager vill vi att varje vara ska ha en streckkod och en lager plats, dessa ska aldrig ändras så vi väljer att använda en tupel för denna data. 
I exemplet nedan har vi definierat en nyckel ids i varje element i warehouse_deluxe och som värde för nyckeln har vi en tupel. Vi lägger till “röd lök” i vårt lager 
och vi avslutar exemplet med att skriva ut en formaterad sträng med alla varor i lagret.

"""
print("-----------------------------------")
warehouse_deluxe = {
    "köttfärs" : { "stock" : 20, "price" : 50, "ids" : (1234, "K14") },
    "grädde" : { "stock" : 80, "price" : 20, "ids" : (3141, "L12") },
    "krossade tomater": { "stock" : 33, "price" : 10, "ids" : (4224, "E13") },
    "gul lök" : { "stock" : 42, "price" : 5, "ids" : (2742, "D02") }
}

warehouse_deluxe["röd lök"] = {}
warehouse_deluxe["röd lök"]["stock"] = 7
warehouse_deluxe["röd lök"]["price"] = 9
warehouse_deluxe["röd lök"]["ids"] = (6314, "D04")

for key in sorted(warehouse_deluxe):
    print("{product} costs {price} and we have {stock} in stock. It has barcode {barcode} and location {location_id}.".format(
        product=key,
        price=warehouse_deluxe[key]["price"],
        stock=warehouse_deluxe[key]["stock"],
        barcode=warehouse_deluxe[key]["ids"][0],
        location_id=warehouse_deluxe[key]["ids"][1]
    ))
print("-----------------------------------")
# skriver ut:
# grädde costs 20 and we have 80 in stock. It has barcode 3141 and location L12.
# gul lök costs 5 and we have 42 in stock. It has barcode 2742 and location D02.
# krossade tomater costs 10 and we have 33 in stock. It has barcode 4224 and location E13.
# köttfärs costs 50 and we have 20 in stock. It has barcode 1234 and location K14.
# röd lök costs 9 and we have 7 in stock. It has barcode 6314 and location D04.

"""
Söka i nästlade datastrukturer

"""

for ind, value in enumerate(["ko", "apa","häst"]):
    print(ind, value)
print("-----------------------------------")
# skriver ut:
# 0 ko
# 1 apa
# 2 häst

print(warehouse_deluxe.items())

search_for = "E13"
for item, data in warehouse_deluxe.items():
    if data["ids"][1] == search_for:
        print(item)

print("-----------------------------------")