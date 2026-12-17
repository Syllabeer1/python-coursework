
import random
"""
Denna fil innehåller kod för kmom03, Marvin-2

"""


"""

Menyval 5, skapa de fyra sista siffrorna i svenska personnummer

Räkna ut personnummer med luhnalgoritmen nedan

finns även en funktion som ber användaren skriva in ett födelsedatum

Detta görs med luhnalgoritmen där första for-loopen multiplicerar varje indexsiffra med 2.
Ifall någon siffra blir större än 9 så blir dessa två siffror en siffersumma istället

andra for-loopen tar varannan siffra i for-loopen och lägger ihop dem utan
att multiplicera

"""
def calculate_luhna_sum(personnummer):

    total = 0

    personnummer = personnummer.replace("-", "")

    for i in range(0, len(personnummer), 2): # Varannan indexposition ska värdet multipliceras 
                                             # med 2 och sedan läggas ihop med totalen
        number1 = int(personnummer[i])
        number1 = number1 * 2

        if number1 > 9:
            number1 = (number1 // 10) + (number1 % 10) # Heltalsdivision och sedan adderas resten

        total = total + number1

    for i in range(1, len(personnummer), 2): # Varannan indexposition med start index1 ska läggas ihop med totalen
        number2 = int(personnummer[i])
        total = total + number2

    return total


def create_ssn(birthdate): #  Skapar funktion och tar emot argument birthdate

    nummer = random.randint(100, 999) # Slumpar fram tre siffror mellan dessa heltal

    personnummer = birthdate + str(nummer) # Skapar de första 9 siffrorna

    total = calculate_luhna_sum(personnummer) # Räknar ut Luhn-summan.

    sista_nr = (10 - total % 10) % 10 # Räknar ut vilket siffra som läggs till så summan ska bli jämnt delbar med 10.

    return birthdate + "-" + str(nummer) + str(sista_nr) # Returnerar det färdiga personnumret

"""
Roll the dice spel. Räknar även med om det finns + eller - (modifier). En svaghet i programmet är att man måste skriva
formatet (xdy-z) där x är antalet tärningar, skriva in ett d och antalet sidor på tärningarna sen även lägga till
ett minus eller plus och sedan ett heltal. Hade gärna viljat göra programmet "smidigare". 
Programmet tar hjälp av att använda indexpositioner i inmatningen.

"""

def roll_dice(dice_input):

    d_position = dice_input.index("d")
    x_tarningar = int(dice_input[:d_position])

    if "+" in dice_input:
        plus_position = dice_input.index("+")
        sidor_tarningar = int(dice_input[d_position + 1:plus_position]) # Lägger till samtliga siffror efter 
                                                                        # d-positionen, fram till index där + förekommer
        event_tillagg = int(dice_input[plus_position + 1:])

    elif "-" in dice_input:
        minus_position = dice_input.index("-")
        sidor_tarningar = int(dice_input[d_position + 1:minus_position]) # Lägger till samtliga siffror efter 
                                                                         #d-positionen, fram till index där - förekommer
        event_tillagg = int(dice_input[minus_position + 1])

    else:
        sidor_tarningar = int(dice_input[d_position + 1:])
        event_tillagg = 0

    summa = 0

    for _ in range (x_tarningar):
        dice_value = random.randint(1, sidor_tarningar)
        summa = summa + dice_value

    if "+" in dice_input: # Om + finns i dice_input, läggs detta ihop till summa
            dice_value = random.randint(1, sidor_tarningar)
            summa = summa + event_tillagg

    elif "-" in dice_input:# Om - finns i dice_input, subtraheras detta i summa
            dice_value = random.randint(1, sidor_tarningar)
            summa = summa - event_tillagg

    return summa # Returnerar värdet efter alla tärningar har kastat




