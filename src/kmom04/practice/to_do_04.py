"""
1. Skapa en funktion som tar emot en lista och ett element.
Elementet ska placeras list i listan

"""

def add_function(the_list: list, element): # Vid anropet rad 16 _the_list = nrs, element = value
    the_list.append(element) # Vid anropet vid rad 25 the_list = names, element = name

def insert_function(the_list: list, element, index: int):
    the_list.insert(index, element)



def main():
    """
    2. Skapa en lista i main som innehåller några heltal
    låt användaren mata in ett heltal
    anropa funktionen för att placera användaren inmatade heltal sist i listan
    """
    nrs = [5, 4, 6, 7]
    value = input("Mata in ett heltal")
    add_function(nrs, value)
    print(nrs)


    """
    3. Skapa en annan lista med några strängar
    Anropa funktionen för att lägga till "last" sist i denna lista
    
    """

    names = ["Kalle", "Lisa", "Britta", "Lars"]
    name = "Pelle"
    add_function(names, name)
    print(names)

    insert_function(names, "Maiden", 0)
    print(names)





if __name__ == "__main__":
    main()
