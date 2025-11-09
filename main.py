"""
License: Apache
Organization: UNIR
"""
import os
import sys

DEFAULT_FILENAME = "words.txt"


def sort_list(items, ascending=True) -> list:
    if not isinstance(items, list):
        raise TypeError(f"No se puede ordenar un objeto de tipo {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items) -> list:
    return list(set(items))


def read_words_from_file(file_path) -> list | None:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"⚠️ Advertencia: El fichero '{file_path}' no existe. Usando lista por defecto.")
        return ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]
    except Exception as e:
        print(f"❌ Error al leer el fichero: {e}")
        sys.exit(1)


def parse_arguments():
    if len(sys.argv) != 3:
        print("Uso: python programa.py <nombre_fichero> <eliminar_duplicados>")
        print("Ejemplo: python programa.py mywords.txt yes")
        sys.exit(1)

    filename = sys.argv[1]
    
    bool_arg = sys.argv[2].lower()
    if bool_arg in {"yes", "true", "1", "si"}:
        remove_duplicates = True
    elif bool_arg in {"no", "false", "0"}:
        remove_duplicates = False
    else:
        print(f"❌ Error: El segundo argumento ('{sys.argv[2]}') debe ser 'yes' o 'no'.")
        sys.exit(1)

    return filename, remove_duplicates


def main():
    filename, remove_duplicates = parse_arguments()

    print(f"🔧 Procesando palabras del fichero: {filename}")
    print(f"🗑️ Eliminar duplicados: {'Sí' if remove_duplicates else 'No'}")
    print("-" * 30)

    file_path = os.path.join(".", filename)
    word_list = read_words_from_file(file_path)

    if remove_duplicates:
        original_count = len(word_list)
        word_list = remove_duplicates_from_list(word_list)
        removed_count = original_count - len(word_list)
        if removed_count > 0:
            print(f"✅ Duplicados eliminados: se eliminaron {removed_count} palabra(s).")
            
    try:
        sorted_list = sort_list(word_list)
        print("\nLista de palabras ordenada:")
        print(sorted_list)
    except TypeError as e:
        print(f"❌ Error fatal en el ordenamiento: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()