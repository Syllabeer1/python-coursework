inp = input("Skriv in ett heltal: ")
try:
    # try blocket
    number = int(inp)
    print(f"10/{number} == {10/number}")
except ValueError:
    # except blocket
    print("Det var inte ett heltal")
except ZeroDivisionError:
    # except dividera med noll block
    print("Du kan inte dividera med 0 brush")