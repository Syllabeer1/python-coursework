""" 

Funktion för att visa leaderboard data


"""


def show_statistics(leaderboard_data):

    players = len(leaderboard_data)

    total_score = 0

    if not leaderboard_data:
        print("Inga spelare i highscore-listan.")

    else:

        for data in leaderboard_data.values():
            total_score = total_score + data["score"]

        print(f"Antal spelare: {players}")
        print(f"Total poäng: {total_score}")

        average_score = total_score // players

        print(f"Genomsnittlig poäng: {average_score}")

        highest_score = 0
        highest_player = ""

        for player in leaderboard_data:
            score = leaderboard_data[player]["score"]

            if score > highest_score:
                highest_score = score
                highest_player = player

        print(f"Högst: {highest_player} ({highest_score} poäng)")

        lowest_score = total_score
        lowest_player = ""
        
        for player in leaderboard_data:
            score = leaderboard_data[player]["score"]
        
            if score < lowest_score:
                lowest_score= score
                lowest_player = player
        
        print(f"Lägst: {lowest_player} ({lowest_score} poäng)")

"""

Funktion för att visa spelare per nivå


"""

def sort_by_score(player):
    return player[1]


def show_by_level(leaderboard_data, level):
    players = []
    
    for name, data in leaderboard_data.items():
            if data["level"] == level:
                players.append((name, data["score"]))

    if len(players) == 0:
            print(f'Inga spelare på nivå "{level}" hittades.')
    else:

        players.sort(key=sort_by_score, reverse=True)

        print(f"Spelare på nivå:  {level} ")

        for name, score in players:
            print(f"{name} ({score} poäng)")

        print(f"Antal: {len(players)}")






    


