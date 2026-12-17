import leaderboard


def main():
    leaderboard_data = {
    "Alice":   {"score": 1500, "level": "Pro"},
    "Bob":     {"score": 800,  "level": "Nybörjare"},
    "Charlie": {"score": 2300, "level": "Elit"},
    "Dana":    {"score": 1200, "level": "Amatör"},
    }

    stop = False
    while not stop:
        print("---------------------------------------")
        print("Hej, välkommen till highscore-listan!")
        print("---------------------------------------")

        print("1) Visa statistik")
        print("2) Visa spelare per nivå")
        print("3) Lägg till eller uppdatera spelare")
        print("4) Ta bort spelare")
        print("q) Avsluta programmet")
        
        choice = input("--> ")

        if choice == "q":
            stop = True

        elif choice == "1":
            leaderboard.show_statistics(leaderboard_data)

        elif choice == "2":
            level = input("Välj nivå: ")
            leaderboard.show_by_level(leaderboard_data, level)

        elif choice == "3":
            name = input("Namn: ")
            score = int(input("Poäng: "))
            level = input("Nivå: ")

            if name in leaderboard_data:
                print(f"Data uppdaterad för {name}.")
                leaderboard_data[name] = {
                    "score": score,
                    "level": level,
                    }
            else:
                leaderboard_data[name] = {
                    "score": score,
                    "level": level,
                }
                print(f"{name} har lagts till.")


        
        elif choice == "4":
            name = input("Skriv ut spelare som ska tas bort: ")
            
            if name in leaderboard_data.keys():
                leaderboard_data.pop(name)
                print(f"{name} har tagits bort.")
            else:
                print(f"Spelaren {name} hittades inte.")

    

        else:
            print("Inte ett menyval, försök igen...") 
        
        if not stop: # Ser till att menyn fortsätter
            input("\n Tryck enter för att fortsätta") 



if __name__ == "__main__":

    main()
