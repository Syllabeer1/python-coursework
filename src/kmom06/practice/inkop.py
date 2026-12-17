def menu():
    print(
        """
1. Show file content
2. Add item, append
3. Replace content
4. Remove an item
        """
        )
    return int(input("Choice: "))

filename = "items.txt"

def readfile():
    with open(filename) as filehandle:
        content = filehandle.read()
    return content

def write_to_file(item):
    with open(filename, "a") as filehandle:
        filehandle.write(item)

def replace_content():
    item = ""
    result = ""
    while item != "q":
        result += item + "\n"
        item = input("Item to add: ")
    write_to_file(result.strip(), "w")
    

def choice(inp):
    if inp == 1:
        print(readfile())
    elif inp == 2:
        write_to_file("\n" + input("Item to add:"))
    elif inp == 3:
        replace_content()
    elif inp == 4:
        pass
    else:
        exit()

if __name__ == "__main__":
    while(True):
        choice(menu())