"""
word_frequency(text) returnerar ett dictionary med orden (key)och deras antal förekomster, dvs frekvens (value) i strängen text

show_frequency(freq_dictionary) skriver ut alla ord med frekvens

word_with_most_occurrences(freq_dictionary) returnerar det ord som förekommer flest gånger

words_with_occurrences_less_than(freq_value, freq_dictionary) returnerar en lista med de ord som har lägre frekvens än freq_value

show_words_sorted_in_alphabetical_order(freq_dictionary)skriver ut orden med frekvens sorterade i alfabetisk ordning

show_words_histogram(freq_dictionary) skriver ut ett horisontellt stapeldiagram. Tips: Du kan vänsterjustera en text i en f-string genom f"{variabel: < n}" där n står för antalet tecken. Exempelvis ger print(f"{word: < 15} ": ") att strängen i variabeln word vänsterjusteras och : placeras efter 20 “positioner”.

"""

"""

word_frequency(text) returnerar ett dictionary med orden (key)och deras antal förekomster, dvs frekvens (value) i strängen text

"""


def word_frequency(text):

    punctuation = ".,:;!?"

    for character in punctuation:
        text = text.replace(character, "")
    
    words = text.lower().split()
    
    frequency = {}


    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1


    return frequency


"""
show_frequency(freq_dictionary) skriver ut alla ord med frekvens

"""

def show_frequency(freq_dictionary):
    
    print(freq_dictionary)



"""
word_with_most_occurrences(freq_dictionary) returnerar det ord som förekommer flest gånger

"""

def word_with_most_occurrences(freq_dictionary: dict):

    most_common_word = ""
    highest_freq = -1

    for word in freq_dictionary:
        if freq_dictionary[word] > highest_freq:
            highest_freq = freq_dictionary[word]
            most_common_word = word
    

    print(most_common_word)
    return most_common_word


"""


words_with_occurrences_less_than(freq_value, freq_dictionary) returnerar en lista med de ord som har lägre frekvens än freq_value


"""

def words_with_occurrences_less_than(freq_value, freq_dictionary):

    words = []

    for word in freq_dictionary:
        if freq_dictionary[word] < freq_value:
            words.append(word)

    print(words)

    return words










"""
show_words_sorted_in_alphabetical_order(freq_dictionary)skriver ut orden med frekvens sorterade i alfabetisk ordning

"""

def show_words_sorted_in_alphabetical_order(freq_dictionary):


    words = sorted(freq_dictionary)

    for word in words:
        print(word, freq_dictionary[word])



    # Sorteras i alfabetisk ordning. sort känns given
    #



    












"""


"""


def show_words_histogram(freq_dictionary):
    for word in freq_dictionary:
        print(f"{word: <15} {'*' * freq_dictionary[word]}")


"""

"""




freq_dictionary = word_frequency("apa apa apa apa apa apa apa Hallå, Hallå, hallå där paj paj paj paj paj")

show_frequency(freq_dictionary)

word_with_most_occurrences(freq_dictionary)

words_with_occurrences_less_than(5, freq_dictionary)

show_words_sorted_in_alphabetical_order(freq_dictionary)

show_words_histogram(freq_dictionary)








    

