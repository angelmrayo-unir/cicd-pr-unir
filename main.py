"""
License: Apache
Organization: UNIR
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
import os
import sys
from typing import Dict, List

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
FALLBACK_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]


@dataclass(frozen=True)
class WordInsights:
    total_words: int
    unique_words: int
    longest_word: str
    palindromes: List[str]
    letter_frequency: Dict[str, int]
    anagram_groups: List[List[str]]


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    # Conserva el orden original y elimina repeticiones.
    return list(dict.fromkeys(items))


def load_words(filename):
    file_path = os.path.join(".", filename)
    if not os.path.isfile(file_path):
        print(f"El fichero {filename} no existe")
        return FALLBACK_WORDS.copy()

    with open(file_path, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def build_word_insights(words):
    safe_words = words if words else FALLBACK_WORDS
    normalized = [word.lower() for word in safe_words]

    grouped_anagrams = defaultdict(list)
    for word in normalized:
        grouped_anagrams["".join(sorted(word))].append(word)

    anagram_groups = []
    for group in grouped_anagrams.values():
        unique_group = sort_list(remove_duplicates_from_list(group))
        if len(unique_group) > 1:
            anagram_groups.append(unique_group)

    anagram_groups = sorted(anagram_groups, key=lambda group: (-len(group), group[0]))

    letter_counter = Counter(char for word in normalized for char in word if char.isalpha())

    return WordInsights(
        total_words=len(normalized),
        unique_words=len(set(normalized)),
        longest_word=max(normalized, key=len),
        palindromes=sort_list([word for word in normalized if len(word) > 2 and word == word[::-1]]),
        letter_frequency=dict(letter_counter.most_common(5)),
        anagram_groups=anagram_groups,
    )


def print_report(words, insights):
    print("\n=== Informe de palabras ===")
    print(f"Total de palabras: {insights.total_words}")
    print(f"Palabras únicas: {insights.unique_words}")
    print(f"Palabra más larga: {insights.longest_word}")

    if insights.palindromes:
        print(f"Palíndromos detectados: {', '.join(insights.palindromes)}")
    else:
        print("Palíndromos detectados: ninguno")

    if insights.letter_frequency:
        top_letters = ", ".join(
            f"{letter}:{count}" for letter, count in insights.letter_frequency.items()
        )
        print(f"Letras más frecuentes: {top_letters}")

    if insights.anagram_groups:
        print("Grupos de anagramas:")
        for group in insights.anagram_groups:
            print(f"- {', '.join(group)}")
    else:
        print("Grupos de anagramas: ninguno")

    print(f"\nLista ordenada: {sort_list(words)}")


if __name__ == "__main__":
    filename = DEFAULT_FILENAME
    remove_duplicates = DEFAULT_DUPLICATES
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    if len(sys.argv) > 2:
        remove_duplicates = sys.argv[2].lower() == "yes"

    print(f"Se leerán las palabras del fichero {filename}")
    word_list = load_words(filename)

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    insights = build_word_insights(word_list)
    print_report(word_list, insights)
