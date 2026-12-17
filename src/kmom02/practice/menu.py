# Fixa så att menyn visas om och om igen tills användaren väljer 3
print("Välkommen")
print("1. Ditt namn")
print("2. Gör en beräkning")
print("3. Avsluta")
choice = input("Ditt val:")

if choice == "1":
    print("du har valt alternativ 1")
elif choice == "2":
    print("du har valt alt 2")
elif choice == "3":
    print("du har valt alt 3")
    exit()
else:
    print("Du har inte valt ett alternativ, välj om!")
choice = input("Ditt val:")

