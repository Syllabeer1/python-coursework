"""
Nu vill vi även registera värdet för respektive föremål,
vi tänker att det kan finnas föremål med samma nman med olika värde
t.ex. att ett Guldmynt som har värdet 400 och ett annat Guldmynt som har värdet 350.
Detta ska vi göra genom att använda tupler
Nycklarna blir (<föremål>, <föremålets värde>), t.ex. ("Guldmynt", 400)


"""

"""
1. Silvermynt med värdet 300 finns det 2 st och
Magiskt ring med värdet 450 finns det 1 st
Dictionaryts namn ska vara game_items
Avsluta med att skriva ut game_items
"""

game_items = {}
game_items[("Silvermynt", 300)] = 2
game_items[("Magisk ring", 450)] = 1

print(game_items)

"""
Låt användaren mata in ett nytt föremål och dess värde samt antalet för detta föremål
och lägg in detta i game_items. Skriv därefter ut game_items


"""

item = input("Föremål: ")
value = int(input("Värde: ")) 
amount = int(input("Antal: "))

game_items[(item, value)] = amount

print(game_items)

"""
Skriv ut endast föreålen.

"""


for item in game_items.keys():
    print(item[0])

"""
4. 
a) Gör ett dictionary där nyckeln är namnet på en student och värdet de kurser studenten går
och se till att Lisa finns med och att hon går kurserna Python och Csharp samt att
Pelle går kurserna Linjär algebra, Diskret matematik, Kompilatorteknik

b) Registera att studenten Maja läser kursen Python och skriv sedan ut dictionaryt

c) Lägg till kursen C++ för Pelle och skriv sedan ut Dictionarit

d) Skriv ut alla studenter och hur många kurser varje student läser

e) Skriva ut de studenter som läser kursen Python


"""

stud_reg_on_courses = {
    "Lisa": ["Python", "csharp"],
    "Pelle": ["Linjär algebra", "Diskret matematik", "Kompilatorteknik"]

}

print(stud_reg_on_courses)
stud_reg_on_courses["Maja"] = ["Python"]

print("--------------------")

print(stud_reg_on_courses)

stud_reg_on_courses["Pelle"].append("C++")

print("--------------------")

print(stud_reg_on_courses)

print("--------------------")

for stud, course_list in stud_reg_on_courses.items():
    print(f"{stud} läser {len(course_list)} kurser")


print("--------------------")

for stud, course_list in stud_reg_on_courses.items():
    if "Python" in course_list:
        print(stud)









