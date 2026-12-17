import random

DICE_MIN_VALUE = 1
DICE_MAX_VALUE = 6
summa = 0
antal = 0
cont = True
rolls = []


number_of_rolls = int(input("Enter the number of rolls: "))
    
for _ in range(number_of_rolls):
    roll = random.randint(DICE_MIN_VALUE, DICE_MAX_VALUE)
    rolls.append(roll)
    summa = summa + roll
    
    
        
    medelvarde = summa / len(rolls)
    print (rolls)
    print (f"Summan blir: {summa}")
    print(f"Medelvärdet är: {medelvarde}")


print (f"Så här många slag blev det {number_of_rolls}")

cont1 = True
while cont:
    print(rolls)
    choice_str = input("Vilka index ska byta plats?")
    if choice_str == "q":
        cont = False
    else:
        indexes = choice_str.split(",")
        fstart = int(indexes[0][0])
        fend = int(indexes[0][2])
        sstart = int(indexes[1][0])
        send = int(indexes[1][2])

        temp = rolls[sstart:send]
        rolls[sstart:send] = rolls[fstart:fend]
        rolls[fstart:fend] = temp