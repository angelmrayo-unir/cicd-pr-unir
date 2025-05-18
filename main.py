"""
License: Apache
Organization: UNIR
"""

import os
import sys
from collections import Counter

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))


def classify_words_by_frequency(words):
    counter = Counter(words)
    repeated = [word for word, count in counter.items() if count > 1]
    unique = [word for word, count in counter.items() if count == 1]
    return repeated, unique


if __name__ == "__main__":
    filename = DEFAULT_FILENAME
    remove_duplicates = DEFAULT_DUPLICATES

    if len(sys.argv) == 3:
        filename = sys.argv[1]
        remove_duplicates = sys.argv[2].lower() == "yes"
    else:
        print("Se debe indicar el fichero como primer argumento")
        print("El segundo argumento indica si se quieren eliminar duplicados")
        sys.exit(1)

    print(f"Se leerán las palabras del fichero {filename}")
    file_path = os.path.join(".", filename)
    if os.path.isfile(file_path):
        word_list = []
        with open(file_path, "r") as file:
            for line in file:
                word_list.append(line.strip())
    else:
        print(f"El fichero {filename} no existe")
        word_list = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]

    # Clasificar palabras repetidas y únicas
    repeated_words, unique_words = classify_words_by_frequency(word_list)

    print("\n🔁 Palabras Repetidas:")
    print(sort_list(repeated_words))

    print("\n✅ Palabras Únicas:")
    print(sort_list(unique_words))

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)
        print("\n🧹 Lista sin duplicados (ordenada):")
        print(sort_list(word_list))
