"""
Lista --> Kan lagra flera element, ett gemensamt namn, identifiera varje element
genom index, indexering med början 0 (mutable)

Dictionary --> Kan lagra flera element, ett gemensamt namn, indetifiera varje element genom
nyckel (key), nyckel måste vara unik, inte ändringsbar (inmutable)

tupel --> En sammansatt enhet av minst två värden, kan vara olika datatyper, inte ändringsbara (inmutable)
Används bla.a när manv ill returnera flera värden från en funktion, t.ex. return "Sven", 2005

"""

"""
Man kan sortera med den separat funktion sorted()
Kan man bestämma vilket element som sortering ska utgå från genom att använda itemgetter

"""

from operator import itemgetter

def show(info: list):
    for elem in info:
        print(elem)
    print("----------------\n")

#namn, antal, pris i varje tupel

hair_things = [
    ("Hårsnodd", 300, 25),
    ("Clips", 66, 8),
    ("Kam", 21, 12),
    ("Borste", 43, 45)
]

result = sorted(hair_things, key = itemgetter(2), reverse = True)

show(result)

empty_dict = {}
articles = {
    "307K": ("Hårsnodd", 300, 25),
    "288J": ("Clips", 66, 8),
    "848K": ("Kam", 21, 12),
    "368M": ("Borste", 43, 45),
    "954G": ("Kam", 9, 15),
}

print (articles["368M"])
result2 = sorted(articles.items(), key = itemgetter(1))
show(result2)
