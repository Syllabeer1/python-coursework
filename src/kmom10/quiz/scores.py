
"""
save_score sparar spelarens resultat i files scores.txt

Funktionen tar emot spelarens namn, svårighetsgrad, poäng, procent 
samt total tid.

Filen öppnas med läget "a" (append), vilket innebär att
nya resultat läggs till längst ned i filen utan att tidigare
resultat försvinner.

Varje resultat sparas på en egen rad och värdena (t.ex. namn, svårighetsgrad)
separeras med semikolon

"""


def save_score(name, difficulty, score, percentage, total_time):
    with open("scores.txt", "a", encoding="utf-8") as file:
        file.write(f"{name};{difficulty.lower()};{score};{percentage:.1f};{total_time}\n")




"""
read_scores läser in alla sparade resultat från scores.txt. 

En try och except används för att hantera om filen inte finns.
Om filen saknas returneras en tom lista istället för att programmet kraschar.

Om filen är tom returneras också en tom lista.

en for-loop går igenom varje rad i filen och split delar upp
information vid varje semikolon.

Kontrollerar att varje rad innehåller fem delar innan den läggs till i listan
scores.

Returnerar sedan listan med alla sparade resultat.

"""



def read_scores():

    try: 
        with open("scores.txt", "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        return []
    
    scores = []

    for line in text.splitlines():
        parts = line.split(";")

        if len(parts) == 5:
            scores.append(parts)

    return scores


"""

sort_scores sortererar resultaten efter vald svårighetsgrad.

En tom lista skapas först. Sedan en for-loop som går igenom alla sparade resultat
och kontrollerar om resultatets svårighetsgrad stämmer med den valda svårighetsgraden.

De resultat som matchar läggs till i listan sorted_scores. Sorterar sedan resultaten efter tid och procent.
Först sorteras resultaten efter tid och därefter efter procent i fallande ordning.
Det innebär att högst procent hamnar först och därefter sorteras resultaten efter tid. 
Till slut så returneras listan.

"""


def sort_scores(scores, difficulty):

    sorted_scores = []

    for result in scores:
        if result[1].lower() == difficulty.lower():
            sorted_scores.append(result)

    sorted_scores.sort(key=get_time)
    sorted_scores.sort(key=get_percentage, reverse=True)

    return sorted_scores


"""
Get time hämtar tid från ett resultat. Fiffiga med result är att [4] alltid har tiden, vilket gör att vi kan använda
enkel lista-funktion till detta som alltid fungerar.

"""

def get_time(result):
    return float(result[4])

"""
Samma som get_time. result[3] innehåller alltid procenten så enkelt att hämta med denna funktion.


"""

def get_percentage(result):
    return float(result[3])


"""
Show_scores visar topplistan för de olika svårighetsgraderna.

Först hämtas alla sparade resultat via read_scores()

om det inte finns några resultat så skrivs ett meddelande ut och funktionen avslutas.

en lista med de olika svårighetsgraderna skapas sedan och en for-loop går igenom varje svårighetsgrad
och anropar sort_scores för att sortera resultaten.

Till slut skrivs spelarens namn, procent ocj poäng ut och resultaten visas separat för varje svårighetsgrad.

"""

def show_scores():
    scores = read_scores()

    if not scores:
        print("Det finns inga sparade resultat ännu")
        return

    difficulties = ["easy", "medium", "hard", "random"]

    for difficulty in difficulties:
        print(f"\n{difficulty}: ")

        sorted_scores = sort_scores(scores, difficulty)

        if not sorted_scores:
            print("Inga resultat")

        for result in sorted_scores:
            name = result[0]
            points = result[2]
            percentage = float(result[3])
            total_time = float(result[4])

            print(
                f"{name:15} " 
                f"{percentage:5.1f}%  "
                f"{points}p    "
                f"{total_time:.2f} s"
            )
