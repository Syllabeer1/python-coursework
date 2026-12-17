import time
import scores
import random

"""
read_file Läser in filerna. Lagt in encoding utf-8 för att svenska tecken ska kunna läsas in korrekt. 
Returnerar sedan texten

"""

def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    return text

"""
questions_split skapar listor av texten i frågorna. text.strip().split med två \n registerar att varje gång det 
finns en tomrad mellan två textrader så ska innehållet sparas i lista.
Viktiga här att att om detta ska fungera så MÅSTE det finns en tomrad mellan varje frågeblock.

"""

def questions_split(text):
    questions_block = text.strip().split("\n\n")
    return questions_block



"""
all_quest hämtar alla frågor från de tre olika svårighetsgraderna och lägger dem i en tom lista.
Sedan loopas listorna igenom för att läsa in varje fil.
Extend används slutligen för att lägga alla frågor i samma lista, och slutligen returneras listan.

"""


def all_quest():

    filenames = [
        "questions/easy.txt",
        "questions/medium.txt",
        "questions/hard.txt",

    ]

    all_questions = []

    for filename in filenames:
        text = read_file(filename)
        all_questions.extend(questions_split(text))

    return all_questions

"""

split_question delar upp frågeblock i olika rader, splitlines används för att varje rad i frågeblocket 
ska bli en egen del i listan
Returnerar sedan listan med de olika delarna av frågan 
(så de kan användas t.ex. lines[2] i question_show.)


"""

def split_question(block):
    lines = block.splitlines()
    return lines


"""
question_show är längre funktion för quizzet och hanterar frågorna.
Listan lines tas emot och skriver ut svarsalternativen.
get_answer skcikas in i från main.py och används för att hämta
spelarens svar.

Först while-loopen kontrollerar om svaret är giltigt. Om spelaren
skriver ? visas en ledtråd. Räknare håller koll om ledtråden
är används.

Funktionen räknas även ut hur lång tid spelaren tar på sig 
att svara. Om svaret är rätt får spelaren poäng. Om en ledtråd
används halveras poängen (i fall med 3 poäng får användaren 2 poäng).
Returnerar poäng om svaret var rätt samt antal använda ledtrådar samt spelarens
svar.

"""

def question_show(lines, number, total, get_answer):

    print()
    print(f"Fråga {number} av {total}")
    print(lines[0])
    print(lines[1])
    print(f"A. {lines[2]}")
    print(f"B. {lines[3]}")
    print(f"C. {lines[4]}")
    print(f"D. {lines[5]}")

    start_time = time.time()
    clue_counter = 0

    answer = get_answer()
    

    while answer not in ("A", "B", "C", "D"):
        if answer == "?":
            print(f" Ledtråd: {lines[8]}")
            if clue_counter == 0:
                clue_counter += 1
        else:
            print("Ogiltigt svar, välj antingen A, B, C, D eller ? för ledtråd")
        answer = get_answer()
        

    answer_correct = lines[6].strip().upper()
    points = int(lines[7])
    clue_points = points // 2
    end_time = time.time()
    question_time = end_time - start_time
    earned_points = 0
    user_answer = answer

    print(f"Tid för frågan: {question_time} sekunder")

    if answer == answer_correct:
        if clue_counter > 0:
            earned_points = points - clue_points
            print(f"Rätt svar! Ledtråd använd. Du får {earned_points}/{points}")
            return earned_points, True, clue_counter, user_answer
     
        print(f"Rätt svar! Du får {points}/{points} poäng! ")
        return points, True, clue_counter, user_answer
    
    print(f"Fel svar! Rätt svar var {answer_correct} "
          f"Du får 0/{points} poäng. ")
    return 0, False, clue_counter, user_answer


"""
Run_quiz är quizzets huvudfunktion med flera parametrar som matas in:
(questions, difficulty, get_answer, get_name, enter_wait). Variabler har skapats
för att vi vill att flera värden startar på 0 och en dictionary och en lista används
för att hålla koll på poäng, rätta svar, kategorier och sammanfattning.

Den först for-loopen går igenom alla frågor och anropar question_show (samspel!)
för att visa frågorna och kontrollera svaren.

Efter quizet räknas resultatet ut och en sammanfattning skrivs ut.
Till sist hämtas spelarens namn och resultatet sparas genom scores.save_score.

"""

def run_quiz(questions, difficulty, get_answer, get_name, enter_wait):

    total = len(questions)

    number = 1
    start_quiz = time.time()
    score = 0
    correct_count = 0
    max_score = 0
    clue_counter = 0
    total_clues = 0
    
    subject_categories = {}
    summary = []

    
    for question in questions:
        lines = split_question(question)
        category = lines[0]

        if category not in subject_categories:
            subject_categories[category] = {"correct": 0, "total": 0}
        subject_categories[category]["total"] += 1

        max_score += int(lines[7])
        
        points, correct, clue_counter, user_answer = question_show(lines, number, total, get_answer)
        score += points
        total_clues += clue_counter

        question_result = {
            "question": lines[1],
            "user_answer": user_answer,
            "correct_answer": lines[6],
            "points": points,
            "max_points": int(lines[7])

        }

        summary.append(question_result)

        
        if correct:
            correct_count += 1
            subject_categories[category]["correct"] += 1
        number += 1

    end_quiz = time.time()
    total_time = end_quiz - start_quiz

    if max_score > 0:
        percentage = score / max_score * 100
    else:
        percentage = 0

    print("\n Kategorier:")

    for category in subject_categories:
        correct_answers = subject_categories[category]["correct"]
        total_questions = subject_categories[category]["total"]

        print(f"{category:15}: {correct_answers}/{total_questions}")


    print(f"Resultat: {correct_count}/{total} rätta svar")
    print(f"Poäng: {score}/{max_score} ({percentage:.1f}%)")
    print(f"Total tid: {total_time} sekunder")
    print(f"Antal använda ledtrådar: {total_clues}")


    print("---------- Sammanfattning --------------------")

    for question_result in summary:


        shortened_question = question_result['question']
        if len(shortened_question) > 30:
            shortened_question = shortened_question[:30] + "..."
        
        print(f"Fråga: {shortened_question}    " 
              f"Ditt svar:{question_result['user_answer']} "
              f"Rätt svar: {question_result['correct_answer']} "
              f"Poäng: {question_result['points']}/{question_result['max_points']}\n")



    name = get_name()

    scores.save_score (
        name,
        difficulty,
        score,
        percentage,
        total_time
    )

    print("ditt resultat har sparats!")

    print("---------------------------------------")
    enter_wait()


"""

I nedanstående funktion används random funktionen random sample. Denna gör att frågor väljs slumpmässigt 
utan att samma fråga förekommer två gånger.

all_quest hämtar alla frågor och len(all_questions) räknas hur många frågor som finns 
och min ser till att det aldrig väljs ut fler frågor än vad som finns.

Returnerar sedan listan med de slumpmässigt valda frågorna så att att main kan köra
random_quiz efter användarens inmatning (valda frågor).


"""


def random_questions (nr_of_questions):

    all_questions = all_quest()

    random_quiz = random.sample(
        all_questions,
        min(nr_of_questions, len(all_questions))

    )
    return random_quiz


