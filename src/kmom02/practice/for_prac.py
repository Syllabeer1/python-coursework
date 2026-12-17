"""
Träningsprogram för for loopar

"""

for i in range(10):
    print(i)

print("Jag är klar med loopen")  

# skriver ut:
# siffrorna 0-9 i följd
# Jag är klar med loopen


"""

Äpplen inom vissa värden


"""

for number_of_apples in range(3, 15):
    if number_of_apples > 10:
        print("Du har mer än 10 äpplen")
    elif 5 < number_of_apples <= 10:
        print("Du blev snabbt mätt och åt bara upp några av äpplena")
    else:
        print("Du åt allt")

"""

Mer for-loopar

"""

for _ in range(5):
    print("Python är ett spännande programmeringsspråk")

#skriver ut:
#Pythron är ett spännande programmeringsspråk 5 gånger

"""
For-loopar med bokstäver


"""

for kaos in "räksmörgås":
    if kaos in "åäö":
        print(kaos)

"""

mer for-loopar med bokstäver


"""

non_letters = ""
for letter in "räkssmörgås":
    if letter not in "åäö":
        non_letters += letter
print(non_letters)

"""

Programmet ska be om input och sedan ska en punkt skrivas
ut mellan varje bokstav.

"""

word = input("Skriv ut ett ord tack!")
new_word = ""
for letter in word:
    new_word = new_word + letter + "."
print(new_word)

"""
For-loop med enumerate övning

"""

result = ""
string = "Python"
print("The letters in " + string + " are: ")
for character in string:
    result += character + ","
print(result)

"""
enumerate övning

"""

the_string = "abc"
result = ""
for counter, element in enumerate(the_string):
    result += str(counter) + "," + element + "\n"
print(result)

"""
For-loop enumerate mer


"""

result = ""
string = "this is an example of using enumerate"
for index, character in enumerate(string):
    if character == " ":
        result += str(index) + " "
print(result)

"""

For övning med lösenordsgenerering
Ska skriva ut koden samt vilken ordning specialtecken är i.

"""
password = ""
result = ""
new_characters = "@£$#%&?!*"

password = input("Skriv in ditt lösenord: ")
for index, character in enumerate(password):
    if character in new_characters:
        result = result + character + ":" + str(index) + " " # resultat + "" + "&" + ": + "0" + " " + = "6:0"
print("Resultat blev: " + result)

 

