
import re
from collections import Counter

with open("News Article for Python Assessment.txt", "r", encoding="utf-8-sig") as file:
    article_text = file.read()

print("News article successfully loaded!")

def count_specific_word(text, search_word):
    count = text.lower().count(search_word.lower())
    return count

word = input("Enter a word to search for: ")

result = count_specific_word(article_text, word)

print("The word", word, "appears", result, "times.")

def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    most_common = word_counts.most_common(1)

    return most_common[0][0]


common_word = identify_most_common_word(article_text)

print("The most common word is:", common_word)


def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if not words:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    average = total_length / len(words)

    return float(average)


average_length = calculate_average_word_length(article_text)

print("Average word length:", average_length)


def count_paragraphs(text):
    if text == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip():
            count += 1

    return count

paragraph_count = count_paragraphs(article_text)

print("Number of paragraphs:", paragraph_count)


def count_sentences(text):
    if text == "":
        return 1

    sentences = re.split(r"[.!?]+", text)

    count = 0

    for sentence in sentences:
        if sentence.strip():
            count += 1

    return count

sentence_count = count_sentences(article_text)

print("Number of sentences:", sentence_count)