"""
License: Apache
Organization: UNIR
"""

import os
import sys
from pathlib import Path

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
FALLBACK_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]

def load_words(filename):
    file_path = Path(filename)
    if file_path.is_file():
        words = []
        with file_path.open("r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                if word:
                    words.append(word)
        return words

    print(f"El fichero {filename} no existe")
    return FALLBACK_WORDS.copy()

def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))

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
        word_list = word_list = load_words(args.filename)

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print(sort_list(word_list))
