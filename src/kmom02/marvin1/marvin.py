#!/usr/bin/env python3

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
Its an eternal loop, until q is pressed.
It should check the choice done by the user and call a appropriate
function.
"""
stop = False
while not stop:
    print(chr(27) + "[2J" + chr(27) + "[;H")
    print(marvin_image)
    print("Hi, I'm Marvin the Lighthouse. I know it all. What can I do you for?")
    print("1) Present yourself to Marvin.")
    print("2) Celsius to Fahrenheit converter")
    print("3) Smaller/Larger game")
    print("4) Swedish Social Security number verifier")
    print("a1) Word compute game")
    print("a2) Multiply figures")
    print("a3) Name merge")
    print("q) Quit.")

    choice = input("--> ")

    if choice == "q":
        print("Bye, bye - and welcome back anytime!")
        stop = True

    elif choice == "1":

        """
        Frågan efter namn
        
        """
        name = input("What is your name? ")
        print("\nMarvin says:\n")
        print(f"Hello {name} - your awesomeness!")
        print("What can I do you for?!")

    elif choice == "2":

        """ 
        This options converts Celsius degrees to Fahrenheit
        """
        celstemperature = float(input("What is the temperature right now in Celsius?"))
        fahrentemp = celstemperature * 9 / 5 + 32
        print("\nMarvin says:\n")
        print(f"It is currently {fahrentemp:.2f} right now")

    elif choice == "3":

        """
        This option will generate different respones from Marvin depending
        if the number is larger or smaller.
        
        """
        print("Hi and welcome to the Smaller/Large game, if you ever want to quit, type: done")

        while True:
            try:
                number1 = int(input("Enter the first number please "))
                break
            except ValueError:
                print("Not a number, try again!")
        while True:
            try:
                number2 = int(input("Enter the second number, please "))
                break
            except ValueError:
                print("not a number!")

        if number1 > number2:
            print("smaller!")
        elif number1 < number2:
            print("larger!")
        else:
            print("same!")

        previousnr = number2

        while True:

            number_input = input("Enter a new number, please: ")
            if number_input == "done":
                break
            try:
                new_number = int(number_input)
                if new_number > previousnr:
                    print("larger!")
                elif new_number < previousnr:
                    print("smaller!")
                else:
                    print("same!")
                previousnr = new_number
            except ValueError:
                print("not a number!")

    elif choice == "4":

        """
        This option will determine whether the input swedish social security number is valid or not
    
        """
    

        total = 0
        personnummer = input("Enter personnummer, 10 numbers: ")
        personnummer = personnummer.replace("-", "")
        if len(personnummer) != 10 or not personnummer.isdigit():
            print("Not valid")
        else:         
            for i in range(0, 10, 2):
                number1 = int(personnummer[i])
                number1 = number1 * 2

                if number1 > 9:
                    number1 = (number1 // 10) + (number1 % 10)
                total = total + number1

            for i in range(1, 10, 2):
                number2 = int(personnummer[i])
                total = total + number2
            if total % 10 == 0:
                print("Valid")
            else:
                print("Not valid")

            print(total)

    elif choice == "a1":
        """
        This option will allow you to use if two words, and if all the letters in the second word
        exists it will type "match" otherwise "no match", and if there are more words in the second 
        word than the first it will also say "No match!".
        
        """
        word1 = input("Write a word please:" )
        word2 = input("Write a second word please:" )
        word3 = True

        for letter in word2:
            if word1.count(letter) < word2.count(letter):
                word3 = False

        if word3 == True:
            print("Match!")
        else:
            print("No match!")


    elif choice == "a2":
        """
        Ths option will check how many times you need to multiply two numbers with each other
        and calculate how many times it needs to do that to get a figure with numbers 0-9 included
        in the final product
        
        """ 

        basenr = int(input("Please enter a number:  "))
        attempts = int(input("How many times should we try? "))
        found = False

        for i in range(attempts + 1):
            basenr_string = str(basenr)
            if ("0" in basenr_string and 
            "1" in basenr_string and 
            "2" in basenr_string and 
            "3" in basenr_string and 
            "4" in basenr_string and 
            "5" in basenr_string and 
            "6" in basenr_string and 
            "7" in basenr_string and 
            "8" in basenr_string and 
            "9" in basenr_string):
                print(i, "times")
                found = True
                break
            basenr = basenr * 2
            
        if found == False:
            print("-1 times")

    elif choice == "a3":
        """
        This option will do the following thing: User will be asked for 2 namned inputs in lowercase. it will
        save all consonants before the first vowel and save it. In the second word it 
        will do the opposite: remove all consonants before the first vowel. 
        The program will then concoct the two words together eg. "brad" 
        and "angelina" becomes "brangelina"
        """

        name1 = input("Write the first name, in lower case please: ")
        name2 = input("Write the second name, in lower case please: ")
        consonants = ""

        while name1 != "" and name1[0] not in "aeiou":
            consonants = consonants + name1[0]
            name1 = name1[1:]

        while name2 != "" and name2[0] in "bcdfghjklmnpqrstvwxyz":    
            name2 = name2[1:]

        name3 = consonants + name2
        print (name3)    


    else:
        print("That is not a valid choice. You can only choose from the menu.")

    if not stop:
        input("\nPress enter to continue...")
