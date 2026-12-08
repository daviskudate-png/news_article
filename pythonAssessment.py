
import re
from collections import Counter



def count_specific_word(text, search_word):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    search_word = search_word.lower()

    count = 0
    index = 0

    while index < len(words):
        if words[index] == search_word:
            count += 1
        index += 1

    return count


def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if words:
        word_counts = Counter(words)
        return word_counts.most_common(1)[0][0]
    else:
        return None


def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count



def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.split(r"[.!?]+", text.strip())

    count = 0

    for sentence in sentences:
        if sentence.strip():
            count += 1

    return count

if __name__ == "__main__":

    with open("News Article for Python Assessment.txt", "r", encoding="utf-8-sig") as file:
        article_text = file.read()

    print("News article successfully loaded!")

    word = input("Enter a word to search for: ")

    result = count_specific_word(article_text, word)
    print("The word", word, "appears", result, "times.")

    common_word = identify_most_common_word(article_text)
    print("The most common word is:", common_word)

    average_length = calculate_average_word_length(article_text)
    print("Average word length:", average_length)

    paragraph_count = count_paragraphs(article_text)
    print("Number of paragraphs:", paragraph_count)

    sentence_count = count_sentences(article_text)
    print("Number of sentences:", sentence_count)
