def read_file(filename):
    with open(filename, "r") as file:
        text = file.read()

    return text

def lines(text):
    count = 0
    for line in text.splitlines():
        if line.strip():
            count += 1
    return count


def words(text):
    word_list = text.split()
    return len(word_list)

def letters(text):
    count = 0

    for character in text:
        if character.isalpha() and character.isascii():
            count += 1
    return count


def count_words(text):
    word_counts = {}
    text = text.lower()
    words = text.split()

    for word in words:
        cleaned_word = ""

        for character in word:
            if 'a' <= character <= 'z':
                cleaned_word += character
        if cleaned_word:
            if cleaned_word in word_counts:
                word_counts[cleaned_word] += 1
            else:
                word_counts[cleaned_word] = 1

    return word_counts
        


def word_frequency(text):
    word_counts = count_words(text)
    return print_frequency(word_counts)

def count_letters(text):
    letters_counts = {}
    text = text.lower()

    for letter in text:
        if 'a' <= letter <= 'z':
            if letter in letters_counts:
                letters_counts[letter] += 1
            else:
                letters_counts[letter] = 1


    return letters_counts


def letter_frequency(text):
    letter_counts = count_letters(text)
    return print_frequency(letter_counts)

def print_frequency(counts):

    total = 0

    for item in counts:
        total += counts[item]

    if total == 0:
        print("Inget att analysera")
        return

    item_list = []

    for item in counts:
        item_list.append((counts[item], item))

    item_list.sort(reverse=True)

    result = ""

    for count, item in item_list[:7]:
        percentage = count / total * 100
        result += f"{item}: {count} | {percentage:.1f}%\n"

    return result.rstrip()


def write_file(result):
    with open("output.txt", "w") as file:
        file.write(str(result))

              
