import questions
import scores


"""
show_menu skriver ut programmets meny.
Här visas de olika alternativen som användaren kan välja mellan,
t.ex. starta quiz med de olika svårighetsgraderna, visa topplistan
eller avsluta programmet.

"""


def show_menu():
    """Meny för quizzet"""
    print("\n --- FrågesportsKAMPEN! ---")
    print("1. Starta quiz (Easy)")
    print("2. Starta quiz (Medium)")
    print("3. Starta quiz (Hard)")
    print("4. Visa topplistan")
    print("5. Slumpmässigt quiz")
    print("q. Avsluta")


"""
get_answer används för att hämta spelarens svar under quizet.
input tar emot vad användaren skriver in och tar bort eventuella mellanslag
med strip. Upper omvandlar svaret till stora bokstäver så att det blir samma format
oavsett vad användaren skriven. Till slut så, kanske viktigast, returneras
svaret så att question_show och run_quiz kan använda det.

"""    

def get_answer():
    return input("Ditt svar (A-D) eller ? för ledtråd: ").strip().upper()

"""
get_name används endast en gång. det är för att sparas användarens namn efter
ett avslutat quiz. Strip används för att ta bort eventuella mellanslag före eller
efter namnet. Sedan returneras namnet så de kan användas i topplistan.

"""


def get_name():
    return input("Skriv in ditt namn: ").strip()


"""
enter_wait gör att programmet pausas tills användaren 
tryckar på enter. Används efter att quizet är avslutat så att 
användaren hinner läsa sitt resultat innan programmet återgår till
menyn.


"""


def enter_wait():
    input("\n Tryck enter för att återgå till menyn.....")



"""
Menyn för programmet och programmets huvudfunktion.

While-loopen ser till så att menyn visas om och om igen tills
användaren antingen väljer att spela, visa topplista eller avsluta
programmet.

Beroende på användarens val anropas olika funktioner från questions.py
och scores.py.

Vid val av svårighetsgrad läses rätt frågefil in och frågorna delas upp med
hjälp av questions_split

Vid slumpmässigt quiz får användaren själv välja antal frågor. En try och 
except används för att kontrollera att användaren skriver in ett heltal och att antalet
frågor är minst 1. 

Funktionerna get_answer, get_name och enter_wait skickas vidare
till run_quiz så att all användarinmatning sker i main.py

Om användaren skriver q avslutas programmet
Om användaren gör ett ogiltigt val visas ett felmeddelande.

"""

def main():
    running = True

    while running:
        show_menu()
        choice = input("Välj ett alternativ: ").strip().lower()

        if choice == "q":
            print("Kom tillbaka för mer spel senare!")
            running = False

        elif choice == "1":
            easy_questions = questions.questions_split(
                questions.read_file("questions/easy.txt")
            )
            questions.run_quiz(easy_questions, "Easy", get_answer, get_name, enter_wait)

        elif choice == "2":
            medium_questions = questions.questions_split(
                questions.read_file("questions/medium.txt")
            )
            questions.run_quiz(medium_questions, "Medium", get_answer, get_name, enter_wait)
    
        elif choice == "3":
            hard_questions = questions.questions_split(
                questions.read_file("questions/hard.txt")
            )
            questions.run_quiz(hard_questions, "Hard", get_answer, get_name, enter_wait)

        elif choice == "4":
            scores.show_scores()

        elif choice == "5":
            random_quiz_starter = True
            while random_quiz_starter == True:

                try:
                    nr_of_questions = int(input("Välj antal frågor till ditt quiz, minst 1:  "))
                    if nr_of_questions >= 1:
                        random_quiz_starter = False
                    else:
                        print("Du måste ange minst 1 fråga!")
                except ValueError:
                    print("Du måste ange ett heltal!")

            selected_questions = questions.random_questions(nr_of_questions)

            questions.run_quiz(selected_questions, "random", get_answer, get_name, enter_wait)


                
        else:
            print("Ogiltigt val, försök igen.")
    



if __name__ == "__main__":
    main()


