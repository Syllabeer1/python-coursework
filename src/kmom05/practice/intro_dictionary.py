"""
Dictionary => på svenska även uppslagstabell, associativ tabell eller nyckel-värde-tabell.

Lite likt en lista men index är för dictionary istället unika nycklar

Nycklarna kan t.ex. vara strängar, heltal, flyttal ... (Datatyper som inte är förändringsbara)

Värdena kan vara av vilken datatyp som helst, t.ex. heltal, sträng, heltal, lista, dictionary

Hjälper oss att "snabbt/enkelt" hitta information/data som är knuten till en nyckel.
Ex: via personnummer skulle vi kunna hitta info som namn, adress, etc för en viss person

all_info = person_info["670913-4321"] # där all_info är det som är knutet till personnumret

en lista(datatypen list) representeras med []
Ett dictionary (datatypen dict) representeras med {}

"""

"""

"""
days_per_month = {
    "Januari": 31,
    "Februari": 28,
    "Mars": 31,
    "April": 30,
    "Maj": 31,
    "Juni": 30,
    "Juli": 31,
    "Augusti": 31,
    "September": 30,
    "Oktober": 31,
    "November": 30,
    "December": 31,
}

# Vi ser att nyckeln och värdet separeras med :, t.ex. "Januari" : 31 när vi
# Skapar dictionary hårdkodat
# Nyckeln är en sträöng och värdet är en heltal

"""
Nu kan vi hita antalet dagar genom att utgå från nyckeln:
Ta reda på antalet dagar i en viss månad


"""

month = input("Mata in månad: ")
print(f"Antalet dagar i {month} är {days_per_month[month]}")

"""
Ex 2: Vi vill registera resultat på ett prov/tenta för varje student

"""
# Skapa ett tomt dictionary för provresultat
results = {}

# Lägg till resultatet 45 för studenten Kaj
results["Kaj"] = 45

# Skriv ut provresultaten
print(results)

# Lägg även till  69 poäng för Svea och 23 poäng för Lisen
results["Svea"] = 69
results["Lisen"] = 23

# Skriv ut
results["Kaj"] = 87
print(results)

# Bestäm antalet resultat
print(len(results))

# Ta bort Svea från resultaten och presenterar det resultat Svea hade.
res = results.pop("Svea")
print(f"Resultatet var {res}")
print(res)


"""


"""







