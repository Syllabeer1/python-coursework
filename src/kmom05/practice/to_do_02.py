"""
En tupel är en samling värden som hör ihop och lagras i en bestämd ordning.
Värdena i en tupel kan inte ändras!!! Man kan komnbinera flera värden i en tupel.

"""



"""
Vi inleder med att kika på ett exempel:
Punkt i ett 2-dim koordinatsystem (x, y) resp punkt i ett 3-dim koordinatsystem (x, y, z)

"""

coord_01 = (30, 5)
print(coord_01)
coord_02 = (55, -1, 6)
print(coord_02)

"""
Man kan komma åt ett element i en tupel genom indexering


"""

print(coord_02[2])

"""
Man kan packa upp en tupel och placera i en variabel

"""

x, y = coord_01
x += 10
print(coord_01)
print(x, y)

"""

Man kan INTE ändra ett värde i en tupel.

"""

 #coord_01[0] = 4 FUNKAR EJ!


"""
Skapa en tupel genom att hämta värden från variabler

"""

x = 88
y = 6
point = (x, y)
print(point)

"""
Tupler kan användas för att från funktioner returnera flera värden som "hör ihop"

"""

def holiday_date(holiday: str, katt = str):
    # här utförs något för att identifiera ett visst datum
    date = None
    if holiday == "christmas eve" and katt == "maiden":
        date = (24, "december", 2026)
    return date

# Anropa funktionen

spec_date = holiday_date("christmas eve", "maiden")
print(spec_date)
day, month, year = spec_date
print(day, month, year)

"""
är följande korrekt? om ja - vad blir det för utskrift. om nej - arför?

"""

lista = [1, 2, 3]
tupel_1 = ("A", lista)

print(lista)
print(tupel_1)
lista.append(5)
print(lista)
print(tupel_1)