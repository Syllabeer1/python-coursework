print("Hello and welcome to the price converter!")
print("Enter a value to convert:")
pris = (input())

if pris.isdigit():
    pris = int(pris)
else:
    print("Invalid value")
    exit()
summa = pris - 10
summa = summa * 1.2
summa = round(summa,2)
print(f"The final price of {pris} after 10 kr discount and 20% tax is: {summa} kr ")
