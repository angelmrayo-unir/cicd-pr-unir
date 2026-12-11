"""
License: Apache
Organization: UNIR
"""

import os
import sys

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
# "utf-8-sig" lee UTF-8 con o sin BOM (lo habitual en el Bloc de notas de Windows).
DEFAULT_ENCODING = "utf-8-sig"
# Si el fichero está guardado en ANSI (cp1252), se reintenta con esa codificación.
FALLBACK_ENCODING = "cp1252"


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))


def read_word_list(file_path):
    for encoding in (DEFAULT_ENCODING, FALLBACK_ENCODING):
        try:
            with open(file_path, "r", encoding=encoding) as file:
                return [line.strip() for line in file]
        except UnicodeDecodeError:
            continue

    raise RuntimeError(f"No se pudo leer {file_path}: codificación no soportada")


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
        word_list = read_word_list(file_path)
    else:
        print(f"El fichero {filename} no existe")
        word_list = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print(sort_list(word_list))
