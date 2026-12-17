def pick(backpack, item, position=None):
    if position is None:
        backpack.append(item)
        print(f"Du plockade upp {item}. ")
       
    else:
        position = int(position)
        if position > len(backpack):
            print(f"Error! Du har inte fickan {position} i din ryggsäck")
            return backpack
        
        backpack.insert(position, item)
        print(f"du placerade in föremål {item} i fick nummer {position} i ryggsäcken")
    
    return backpack

def inventory(backpack):
    print(f"Din ryggsäck innehåller just nu {len(backpack)} föremål")

    for item in backpack:
        print(item)


def drop(backpack, item):
    try:
        backpack.remove(item)
        print(f"Du har plockat ut föremålet {item} från din ryggsäck")
    except ValueError:
        print(f"Error! {item} finns inte i din ryggsäck ")
    return backpack

def swap(backpack,item1, item2):

    try:
        position1 = backpack.index(item1)
        position2 = backpack.index(item2)
        backpack[position1], backpack[position2] = backpack[position2], backpack[position1]
        print(f"Du har nu bytt plats på föremålet som fanns på  {item1} med föremålet som fanns på {item2}")

    except ValueError:
        print(f"Error! {item1} och {item2} finns inte i din ryggsäck")
    

    return backpack
