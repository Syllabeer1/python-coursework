"""
Definiera en funktion test01 som skriver en sträng på fil
inparameter: filnamnet och stränget

"""
def test01(filename: str, what: str):
    with open(filename, "w") as file:
        file.write(what)

"""
Definiera en funktion test02 som skriver innehållet i en lista med strängar på fil
inparametrar: filnamnet och listan

"""

def test02(filename: str, what: list):
    with open(filename, "w") as file:
        file.writelines(what)


def main():
    test01("test01.txt", "Nya försök")
    colors_01 = ["Gul", "Röd", "Grön"]
    test02("test02.txt", colors_01)
    result = test03("test02.txt")
    print(result)


    result1 = test04("test02.txt")
    print(result1)

"""
Definiera en funktion test03 som läser all text från en fil till en sträng som ska returneras

"""

def test03(filename: str):
    with open(filename, "r") as file:
        result = file.read()
    return result


def test04(filename: str):
    with open(filename, "r") as file:
        result = file.readlines()

    return result


if __name__ == "__main__":
    main()



