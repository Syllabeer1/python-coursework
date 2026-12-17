"""
Låt användaren mata in ett lösenord och hen har max 3 försök på sig

"""

def check_password():

    ok = False
    PASS_WORD = "PYTHON"
    counter = 1
    user_input = input(f"Mata in lösenordet (försök {counter})")

    while user_input != PASS_WORD and counter < 3:
        print("Fel lösen, försök igen")
        counter += 1
        user_input = input(f"Mata in lösenordet (försök {counter})")
        
    if user_input == PASS_WORD:
      ok = True
    return ok

was_ok = check_password()
if was_ok:
   print("OK")
else:
   print("Fel!")
