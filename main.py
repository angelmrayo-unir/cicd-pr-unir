"""
License: Apache
Organization: UNIR
"""

import argparse
import os


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Lee palabras de un fichero (una por línea), opcionalmente quita duplicados y ordena."
    )
    parser.add_argument("filename", help="ruta al fichero con la lista de palabras")
    parser.add_argument(
        "dup",
        choices=("yes", "no"),
        help="yes para eliminar duplicados, no para mantener la lista",
    )
    order = parser.add_mutually_exclusive_group()
    order.add_argument(
        "--asc",
        action="store_true",
        help="orden ascendente (predeterminado si no indicas --desc)",
    )
    order.add_argument("--desc", action="store_true", help="orden descendente")
    args = parser.parse_args()

    filename = args.filename
    remove_duplicates = args.dup == "yes"
    ascending = not args.desc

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

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print(sort_list(word_list, ascending=ascending))
