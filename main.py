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


def count_occurrences(items):
    return Counter(items)


def count_letters(word):
    return sum(1 for char in word if char.isalpha())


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
        word_list = ["Homero", "Marge", "Lisa", "Bart"]

    occurrences = count_occurrences(word_list)

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    word_list = sort_list(word_list)
    print(word_list)

    for word in word_list:
        times = occurrences[word]
        times_text = "vez" if times == 1 else "veces"
        print(f"{word}: aparece {times} {times_text}, tiene {count_letters(word)} letras")