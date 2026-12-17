import marvin2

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
"""
Menyval för programmet Marvin

"""
def main():
        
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

"""
Stänger av programmet Marvin. 
"""

def quitapp():
    print("Bye, bye - and welcome back anytime!")
    return True # Genom att flagga stop = True avbryts while-loopen, programmet stängs ner


"""

1. Funktion som frågar efter ditt namn!

"""

def greet():
    name = input("What is your name? ")
    print("\nMarvin says:\n")
    print(f"Hello {name} - your awesomeness!")
    print("What can I do you for?!")


"""
 Funktion för en Celsius till Fahrenheit konverterare

"""

def celsius_to_fahrenheit():
    celstemperature = float(input("What is the temperature right now in Celsius?"))
    fahrentemp = celstemperature * 9 / 5 + 32
    print("\nMarvin says:\n")
    print(f"It is currently {fahrentemp:.2f} right now")


"""
Funktion för att jämföra nummer, Marvin kommer säga till om siffran efter andra siffran
är större, lika med, eller mindre. Detta görs till programmet stängs av med inmatningen
'done'
"""

def compare_numbers():
    print("Hi and welcome to the Smaller/Large game, if you ever want to quit, type: done")
    latestnr = None # Finns inget nummer från början
    stop = False # Booleans uttryck för att se till att loopen fortsätter tills "done"
    prompt = "Enter the first number, please: "

    while not stop:
        new_nr = input(prompt)

        if new_nr == "done":
            stop = True

        else:
            try:
                new_nr = int(new_nr)
                if latestnr is None:
                    latestnr = new_nr
                    prompt = "Enter a new number please, type done whenever you are done with the assignment "
                else:
                    if new_nr > latestnr:
                        print("larger!")
                    elif new_nr < latestnr:
                        print("smaller!")
                    else:
                        print("same!")

                    latestnr = new_nr
            except ValueError:
                print("Not a number, please try again ")


"""
Detta menyval avgör om inmatat personnummer är giltigt eller ej.
        
"""

def validate_ssn():


    personnummer = input("Enter personnummer, 10 numbers, please: ")
    personnummer = personnummer.replace("-", "")
    if len(personnummer) != 10 or not personnummer.isdigit():
        print("Not valid")
        return
    
    total = marvin2.calculate_luhna_sum(personnummer)

    if total % 10 == 0:
        print("Valid")
    else:
        print("Not valid")

"""
Det här alternativet låter dig ange två ord. Om alla bokstäver i det andra ordet finns 
i det första ordet skrivs "match" ut. Annars skrivs "no match" ut. Om det andra ordet dessutom 
innehåller fler bokstäver än det första ordet skrivs också "No match!" ut.
            
"""
def match():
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

"""

Detta programval frågar efter två tal. Det första talet ska sedan multipliceras
med det andra talet och sedan ska utmantning av text ske med antal gånger det tog
för siffra ett och siffra två att multiplicera och generera ett tal som har samtliga
siffror mellan 0-9

"""
def zero_to_nine():            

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

"""
This option will do the following thing: User will be asked for 2 namned inputs in lowercase. it will
save all consonants before the first vowel and save it. In the second word it 
will do the opposite: remove all consonants before the first vowel. 
The program will then concoct the two words together eg. "brad" 
and "angelina" becomes "brangelina"

"""
def namemerge():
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





           




    
