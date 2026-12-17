"""
1. Skapa en lista med bilmärkerna Volvo, BMW, Toyota, Ford, Lexus, Renault Opel

"""

cars = ["Volvo", "BMW", "Toyota", "Ford", "Lexus", "Renault", "Opel"]

"""

2. Skapa en ny lista med de 3 första bilmärkerna

"""

cars_three_first = cars[0:3]
print(cars)
print(cars_three_first)

"""

3. Skapa en annan ny lista med bilmärkerna mellan 2 och 5

"""

cars_between_2_and_5 = cars[2:5]
print(cars_between_2_and_5)

"""
4. Skapa en ny lista utan de sista 2 bilmärkena

"""

cars_except_last_2 = cars[:-2]
print(cars_except_last_2)

"""

5.  Sätt samman listorna [1, 2, 3] och [4, 5]

"""

sum_list = [1, 2, 3] + [4, 5]
print(sum_list)

lista = [1,2,3]
lista.extend([4,5])

print(lista)

"""

Vad är det sker vid tilldelningen egentligen?


"""