"""
License: Apache
Organization: UNIR
"""

import os
import sys
import argparse

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False

def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")
    return sorted(items, reverse=(not ascending))

def remove_duplicates_from_list(items):
    # Mantener el orden original al eliminar duplicados
    return list(dict.fromkeys(items))

def leer_palabras_de_archivo(filename):
    file_path = os.path.join(".", filename)
    if os.path.isfile(file_path):
        try:
            with open(file_path, "r") as file:
                return [line.strip() for line in file]
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
            sys.exit(2)
    else:
        print(f"El fichero {filename} no existe. Se usará una lista de ejemplo.")
        return ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]

def main():
    parser = argparse.ArgumentParser(description="Ordena palabras de un archivo y elimina duplicados opcionalmente.")
    parser.add_argument("filename", nargs="?", default=DEFAULT_FILENAME, help="Nombre del archivo de palabras (uno por línea)")
    parser.add_argument("--remove-duplicates", action="store_true", help="Eliminar palabras duplicadas manteniendo el orden")
    args = parser.parse_args()

    print(f"Se leerán las palabras del fichero {args.filename}")
    word_list = leer_palabras_de_archivo(args.filename)

    if args.remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print("Lista ordenada:")
    print(sort_list(word_list))

if __name__ == "__main__":
    main()
