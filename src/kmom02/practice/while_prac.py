number = 2

while number < 20:
    print(number)
    number = number + number

# skriver ut: 2 4 8 16


"""
While-övning

"""

while True:
    user_input = input("Skriv in antal äpplen (eller q för avslut): ")
    if user_input == "q":
        print("Du är nu klar med att äta äpplen.")
        print("Hej då!")
        break
    else:
        try:
            number_of_apples = int(user_input)
        except ValueError:
            print("Oj! Du skrev inte in en siffra.")
            continue
        if number_of_apples > 10:
            print("Du har mer än 10 äpplen")
        elif 5 < number_of_apples <= 10:
            print("Du blev snabbt mätt och åt bara upp några av dina äpplen")
        else:
            print("Du har nog varit hungrig och ätit upp dina äpplen")

"""
Tärningsspel

"""

import random

MIN = 1
MAX = 6

dice_value1 = random.randint(MIN, MAX)
dice_value2 = random.randint(MIN, MAX)

while True:
    print(str(dice_value1) + " " + str(dice_value2))
    dice_value1 = random.randint(MIN, MAX)
    dice_value2 = random.randint(MIN, MAX)
    user_input = input("Skriv q för avslut, annars tryck enter eller valfritt tecken för att kasta tärning igen")
    if user_input == "q":
        print("Hej då!")
        break