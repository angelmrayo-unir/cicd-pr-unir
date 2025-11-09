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


def count_words(items):
    """
    Función que cuenta el número total de palabras en la lista
    """
    return len(items)


def get_word_statistics(items):
    """
    Función que proporciona estadísticas sobre las palabras
    """
    total_words = len(items)
    unique_words = len(set(items))
    avg_length = sum(len(word) for word in items) / total_words if total_words > 0 else 0
    return {
        "total_palabras": total_words,
        "palabras_unicas": unique_words,
        "longitud_promedio": round(avg_length, 2)
    }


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

    if remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    sorted_words = sort_list(word_list)
    print(sorted_words)

    # Mostrar estadísticas de las palabras
    stats = get_word_statistics(word_list)
    print(f"\nEstadísticas:")
    print(f"Total de palabras: {stats['total_palabras']}")
    print(f"Palabras únicas: {stats['palabras_unicas']}")
    print(f"Longitud promedio: {stats['longitud_promedio']} caracteres")
