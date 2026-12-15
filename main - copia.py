"""
License: Apache
Organization: UNIR
"""

import argparse
import sys
from pathlib import Path

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
FALLBACK_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]


def parse_bool(value):
    normalized = value.strip().lower()
    truthy_values = {"yes", "true", "1", "si", "sí", "y"}
    falsy_values = {"no", "false", "0", "n"}

    if normalized in truthy_values:
        return True
    if normalized in falsy_values:
        return False
    raise ValueError(f"Valor booleano no valido: {value}")


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Lee palabras desde un fichero, opcionalmente elimina duplicados y las ordena."
    )
    parser.add_argument(
        "filename",
        nargs="?",
        default=DEFAULT_FILENAME,
        help="Fichero de entrada (por defecto: words.txt)",
    )
    parser.add_argument(
        "remove_duplicates",
        nargs="?",
        default="yes" if DEFAULT_DUPLICATES else "no",
        help="Eliminar duplicados: yes/no (por defecto: no)",
    )

    args = parser.parse_args(argv)
    try:
        args.remove_duplicates = parse_bool(args.remove_duplicates)
    except ValueError as err:
        parser.error(str(err))

    return args


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise TypeError(f"No se puede ordenar el tipo {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(dict.fromkeys(items))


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


def main(argv=None):
    args = parse_args(argv if argv is not None else sys.argv[1:])

    print(f"Se leerán las palabras del fichero {args.filename}")
    word_list = load_words(args.filename)

    if args.remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print(sort_list(word_list))


if __name__ == "__main__":
    main()
