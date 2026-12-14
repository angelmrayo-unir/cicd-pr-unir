"""
License: Apache
Organization: UNIR
"""

import argparse
import os
import sys

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
FALLBACK_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise TypeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    # dict.fromkeys conserva el orden de aparición, a diferencia de set()
    return list(dict.fromkeys(items))


def read_words(filename):
    """Lee una palabra por línea, ignorando espacios y líneas vacías."""
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Ordena una lista de palabras leída de un fichero."
    )
    parser.add_argument("filename", help="ruta al fichero con una palabra por línea")
    parser.add_argument(
        "dup",
        type=str.lower,
        choices=["yes", "no"],
        help="yes para eliminar palabras duplicadas, no para mantenerlas",
    )
    parser.add_argument(
        "--desc", action="store_true", help="ordena de forma descendente"
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    print(f"Se leerán las palabras del fichero {args.filename}")
    if os.path.isfile(args.filename):
        word_list = read_words(args.filename)
    else:
        print(f"El fichero {args.filename} no existe", file=sys.stderr)
        word_list = list(FALLBACK_WORDS)

    if args.dup == "yes":
        word_list = remove_duplicates_from_list(word_list)

    print(sort_list(word_list, ascending=not args.desc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
