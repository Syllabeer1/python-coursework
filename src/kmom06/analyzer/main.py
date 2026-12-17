import analyzer

def main():
    filename = "phil.txt"
    text = analyzer.read_file(filename)
    menu = True

    while menu == True:
        command = input("Ange kommando: ").strip().lower()

        if command == "lines":
            print(analyzer.lines(text))

        elif command == "words":
            print(analyzer.words(text))

        elif command == "letters":
            print(analyzer.letters(text))

        elif command == "q":
            menu = False

        elif command == "change":

            new_filename = input("Ange filnamn: ").strip()

            if new_filename == "phil.txt" or new_filename == "lorum.txt":
                filename = new_filename
                text = analyzer.read_file(filename)
                print(f"Bytte till {filename}")

            else:
                print("Ogiltigt filnamn")

        elif command == "word_frequency":
            print(analyzer.word_frequency(text))

        elif command == "letter_frequency":
            print(analyzer.letter_frequency(text))

        elif command == "all":
            print("Rader: ", analyzer.lines(text))
            print("Ord: ", analyzer.words(text))
            print("Bokstäver:", analyzer.letters(text))
            print(analyzer.word_frequency(text))
            print(analyzer.letter_frequency(text))

        elif command.startswith("write "):
            parts = command.split(maxsplit=1)
            choice = parts[1]

            if choice == "lines":
                result = analyzer.lines(text)
            elif choice == "words":
                result = analyzer.words(text)
            elif choice == "letters":
                result = analyzer.letters(text)
            elif choice == "word_frequency":
                result = analyzer.word_frequency(text)
            elif choice == "letter_frequency":
                result = analyzer.letter_frequency(text)
            
            
            else:
                print("Ogiltigt val för write.")
                continue

            analyzer.write_file(result)
            print("Din textfil är sparad i output.txt")

        else:
            print("Okänt kommando")

    

if __name__ == "__main__":
    main()
