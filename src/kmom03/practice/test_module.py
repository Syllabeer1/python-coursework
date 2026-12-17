"""
Funktion: en separat körbar del som löser en specifik uppgift

namngivning: Samma som för variabler

def nam(parameterlista):
    kropp, satser som exekveras
    kan finnas return

anrop: anger namnet på funktionen som skickar argument som levereras till parametrar

"""

"""
I denna fil ska det finnas två funktioner

1. calculate_rectrangel_area som beräknas och returnerar arean av en rektangel

2. generate_numbers som slumpar fram ett antal värden inom intervallet [0.. max_värde] 
och returnerar en sträng med de slumpade värdena, antal värden och 
max-värdet ska inte vara bestämda.

Ex: 5 värden inom [0.70] t.ex. resultera i "3 66 8 12 4"


"""

"""
1.
"""

def calculate_rectangle_area(height,width):
    area = height * width
    return area # Returnerar inte variabeln, utan VÄRDET. Return avslutar funktionen.

area = calculate_rectangle_area(10, 5)

"""
2.
"""
from random import randint # importerar hela modulen

def generate_numbers(nr_of, max_value):
    result = ""
    for _ in range(nr_of): # _ kan användas till inget speciell
        nr = randint(0, max_value)
        result += str(nr) + " "
    return result

""" 
3. main funktion
"""

def main():
    print(calculate_rectangle_area(4, 7))
    print(calculate_rectangle_area(10, 20))
    res = generate_numbers(2, 700)
    print(res)

if __name__ == "__main__":
    main()
        
        



