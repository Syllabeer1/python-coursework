"""
1. 
"""


throwing_events = ["hammer", "discus", "weight"]
throwing_events.insert(1, "shotput")
throwing_events.append("longjump")
throwing_events.insert(3, "javelin")
throwing_events.remove("longjump")
print(len(throwing_events))


"""
2.

"""

my_list = [ 1, "hej", "på", "dig", 100]
print(my_list[1:4])
print(my_list[:-2])
print(my_list[::-1])


"""
Curve_Grades funktion

"""

def curve_grades(grades,bonus):
    for i in range(len(grades)):
        grades[i] = min(grades[i] + bonus, 100)


grades = [72, 85, 90, 99]
print("Before:", grades)

curve_grades(grades, 5)

print("after: ", grades)


"""

lägga till i container / jämfört


"""

def add_item(item, container=[]):
    container.append(item)
    return container

print(add_item("apple"))
print(add_item("banana"))


"""



"""


def add_item2(item2, container2=None):
    if container2 is None:
        container2 = []
    container2.append[item2]
    return container2

print(add_item("pollo"))
print(add_item("mongo"))


"""

Matrix


"""

matrix = [[0]*3]*3
matrix[0][0] = 1
print(matrix)

"""

Seminarium uppgifter


"""

klasslista = ["Anna", "Bo", "Carla", "David", "Sara"]
klasslista.extend(["Alexander", "Alve"])
klasslista.insert(1, "Teo")
klasslista.remove("Carla")
klasslista.pop()

print(len(klasslista))

klasslista

klasslista.sort()

print(klasslista)











                   