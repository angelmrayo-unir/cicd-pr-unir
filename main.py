"""
License: Apache
Organization: UNIR
"""

import os
import sys

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))


def count_duplicates(items):
    """
    Cuenta cuántas veces aparece cada palabra duplicada (más de 1 vez).
    Retorna una lista de tuplas (palabra, cantidad) para palabras que aparecen más de una vez.
    """
    word_count = {}
    for item in items:
        word_count[item] = word_count.get(item, 0) + 1
    
    duplicates = [(word, count) for word, count in word_count.items() if count > 1]
    return sorted(duplicates, key=lambda x: x[1], reverse=True)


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

    duplicates = count_duplicates(word_list)
    
    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    print("\n=== PALABRAS ORDENADAS ===")
    print(sort_list(word_list))
    
    if duplicates:
        print("\n=== PALABRAS DUPLICADAS ENCONTRADAS ===")
        for word, count in duplicates:
            print(f"  '{word}': encontrada {count} veces")
    else:
        print("\n=== No se encontraron palabras duplicadas ===")
