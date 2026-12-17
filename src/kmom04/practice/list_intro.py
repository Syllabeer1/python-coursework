"""
Lista: som en byrå som anpssar sin storlek efter antalet lådor.
Varje låda numreras och numreringen börjar på 0.
Finns inga "hålrum"
Innehåller listan 4 element (byrån 4 lådor) är dessa numrerade, 0, 1, 2, 3

index: 0,1,2,3
=
element: a,b,c,d

"""

"""
För att skapa listan kan man t.ex. skriva ["A", "B", "C", "D"]

Ett exempel på en lista med heltal


index:    0,   1,   2
element: 555, 222, 888
a_list = ["one", "two]

"""


"""

För att komma åt ett specifikt element i listan behöver man ange namnet och index:
a_list[0] => "one"
a_list[1] => "two"

"""

"""
En lista har en del funktioner som är knutna till listan.
Dessa anropas genom punkt-notation, t.ex.
a_list.append(elem) => Lägger till elem efter de element som redan finns i listan
a_list.pop(1) => Tar bort och returnerar det element som finns på index 1

"""

"""
Skapa en tom lista, skriv ut, lägg till ett element, skriv ut, lägg till ett element till....

"""

a_list = [] # blir en tom lista
print(a_list)
a_list.append(123)
print(a_list)
a_list.append("lol")
print(a_list)
a_list.insert(1, "Tjohoo")
print(a_list)
print(len(a_list))



