def word_frequency(text):
    # Ta bort skiljetecken
    punctuation = ".,;:!?"
    
    for character in punctuation:
        text = text.replace(character, "")

    # Gör alla ord till små bokstäver
    text = text.lower()

    # Skapa dictionary
    frequency = {}

    # Gå igenom alla ord
    words = text.split()

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency





def show_frequency(freq_dictionary):
    for word in freq_dictionary:
        print(word, freq_dictionary[word])


def word_with_most_occurrences(freq_dictionary):
    most_common_word = ""
    highest_frequency = 0

    for word in freq_dictionary:
        if freq_dictionary[word] > highest_frequency:
            highest_frequency = freq_dictionary[word]
            most_common_word = word

    return most_common_word


def words_with_occurrences_less_than(freq_value, freq_dictionary):
    words = []

    for word in freq_dictionary:
        if freq_dictionary[word] < freq_value:
            words.append(word)

    return words


def show_words_sorted_in_alphabetical_order(freq_dictionary):
    words = list(freq_dictionary.keys())
    words.sort()

    for word in words:
        print(f"{word: <15} {freq_dictionary[word]}")


def show_words_sorted_by_occurrences(freq_dictionary):
    words = list(freq_dictionary.keys())

    # Sortera först efter antal förekomster
    # utan lambda
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if freq_dictionary[words[i]] > freq_dictionary[words[j]]:
                temp = words[i]
                words[i] = words[j]
                words[j] = temp

    for word in words:
        print(f"{word: <15} {freq_dictionary[word]}")


def show_words_histogram(freq_dictionary):
    for word in freq_dictionary:
        print(f"{word: <15} {'*' * freq_dictionary[word]}")



text = """
Detta är en text. Detta är en enkel text!
Texten används för att testa programmet.
"""

freq = word_frequency(text)

print("Alla ord och deras frekvens:")
show_frequency(freq)

print()

print("Ord som förekommer flest gånger:")
print(word_with_most_occurrences(freq))

print()

print("Ord som förekommer färre än 2 gånger:")
print(words_with_occurrences_less_than(2, freq))

print()

print("Alfabetisk ordning:")
show_words_sorted_in_alphabetical_order(freq)

print()

print("Sorterade efter antal förekomster:")
show_words_sorted_by_occurrences(freq)

print()

print("Histogram:")
show_words_histogram(freq)