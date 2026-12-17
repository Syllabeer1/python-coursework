#!/usr/bin/env python3
import marvin1
import marvin2
import inventory

"""
Marvin with a simple menu to start up with.
Marvin doesnt do anything, just presents a menu with some choices.
You should add functinoality to Marvin.
"""

marvin_image = r"""
        .n.                     |
       /___\          _.---.  \ _ /
       [|||]         (_._ ) )--;_) =-
       [___]           '---'.__,' \
       }-=-{                    |
       |-" |
       |.-"|                p
~^=~^~-|_.-|~^-~^~ ~^~ -^~^~|\ ~^-~^~-
^   .=.| _.|__  ^       ~  /| \
 ~ /:. \" _|_/\    ~      /_|__\  ^
.-/::.  |   |""|-._    ^   ~~~~
  `===-'-----'""`  '-.              ~
                 __.-'      ^

"""

"""
Its an eternal loop, until q is pressed       .
It should check the choice done by the user and call a appropriate
function.
"""
def main(): # funktion för meny
    backpack = []
    stop = False
    while not stop:
        print(chr(27) + "[2J" + chr(27) + "[;H")
        print(marvin_image)
        print("Hi, I'm Marvin the Lighthouse. I know it all. What can I do you for?")
        print("1) Present yourself to Marvin.")
        print("2) Celsius to Fahrenheit converter")
        print("3) Smaller/Larger game")
        print("4) Swedish Social Security number verifier")
        print("5) Create Social Security number")
        print("6) Roll the dice-game")
        print("a1) Word compute game")
        print("a2) Multiply figures")
        print("a3) Name merge")
        print("q) Quit.")

        choice = input("--> ")

        if choice == "q":
            stop = marvin1.quitapp() # Stänger av programmet Marvin!

        elif choice == "1":
            marvin1.greet() # Anropar hälsningsfunktionen i Marvin

        elif choice == "2":
            marvin1.celsius_to_fahrenheit() # Anropar funktionen Celsius --> Fahrenheit

        elif choice == "3":
            marvin1.compare_numbers() # Anropar funktionen att jämföra tal

        elif choice == "4":
            marvin1.validate_ssn() # Anropar validate_ssn,anropar calculate luhna_sum för att validera personnummer

        elif choice == "5":
            birthdate = input("Hej, skriv in ditt födelsedatum, tack! ")
            ssn = marvin2.create_ssn(birthdate)
            print(ssn)

        elif choice == "6":
            dice_input = input("Hej, Mata in hur många kast med följande format: \n "
            "(xdy) där x är antalet kast och y är antalet sidor på tärningen. Du kan även \n " \
            "lägga till + eller - och en siffra för att addera eller subtrahera: ")
            resultkast = marvin2.roll_dice(dice_input)
            print(f"{dice_input}: {resultkast}")


        elif choice == "a1":
            marvin1.match() # Anropar funktionen wordmatch

        elif choice == "a2":
            marvin1.zero_to_nine() # Anropar funktionen tal med samtliga siffror mellan 0-9

        elif choice == "a3":
            marvin1.namemerge() # Anropar funktion som slår ihop två namn T.ex. "Brad" och "Angelina" = "Brangelina"

        elif "inv pick" in choice:
            delar = choice.split()
            item = delar[2]

            if len(delar) == 4:
                position = int(delar[3]) 
                backpack = inventory.pick(backpack, item, position)
            else:
                backpack = inventory.pick(backpack,item)    

        elif "inv drop" in choice:
            delar = choice.split()
            item = delar[2]
            backpack = inventory.drop(backpack,item)

        elif "inv swap" in choice:
            delar = choice.split()
            item1 = delar[2]
            item2 = delar[3]
            
            backpack = inventory.swap(backpack, item1, item2)

            


        elif choice ==  "inv":
            inventory.inventory(backpack)
            


        else:
            print("That is not a valid choice. You can only choose from the menu.") 

        if not stop: # Ser till att menyn fortsätter
            input("\nPress enter to continue...") 

if __name__ == "__main__": # Anropar funktionen main
    main()            
