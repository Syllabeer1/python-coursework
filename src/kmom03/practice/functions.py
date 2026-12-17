# Är en separat körbar del som lösr en specifik uppgif


"""

def funktions_namn(parameterlista):
    satser som bildar funktionens block/kropp


"""

# är en funktion som endast skriver ut text
def show_text():
    print("Greetings")

def show_argument(text):
    print(text)

def show_argument_nr_of_times(text, nr_of_times):
    for nr in range(nr_of_times):
        print(text)

def get_text():
    text = "Halloj" # Text är en lokal variabel inom funktionen get_text
    return text

def check_password():

    ok = False
    PASS_WORD = "PYTHON"
    counter = 1
    user_input = input(f"Mata in lösenordet (försök {counter})")

    while user_input != PASS_WORD and counter < 3:
        print("Fel lösen, försök igen")
        user_input = input(f"Mata in lösenordet (försök {counter})")
        counter += 1

    if user_input == PASS_WORD:
      ok = True
    return ok


"""
show_text()
print("########")
show_text()
print()
show_argument("Python")
show_argument("Är jättekul")
name = "Betty"
show_argument(name)
print()
show_argument_nr_of_times("Hepp!", 6, "lol")
show_argument_nr_of_times("Poooo", 3, "lol")

"""

my_text = get_text()
print(my_text)
print()
show_argument(my_text)


