for number in range(1, 101):
    if number % 3 == 0:
        print("Fizz", end= "")
    if number % 5 == 0:
        print("Buzz", end="")
    if number % 3 != 0 and number % 5 != 0:
        print(number, end="")
    print(end=", ")