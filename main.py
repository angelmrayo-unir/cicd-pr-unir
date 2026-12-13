"""
License: Apache
Organization: UNIR
"""

import argparse
from pathlib import Path

DEFAULT_FILENAME = "words.txt"
DEFAULT_DUPLICATES = False
DEFAULT_ASCENDING = True
FALLBACK_WORDS = ["ravenclaw", "gryffindor", "slytherin", "hufflepuff"]


def sort_list(items: list[str], ascending: bool = True) -> list[str]:
    """Ordena una lista de cadenas de forma ascendente o descendente."""
    if not isinstance(items, list):
        raise TypeError(f"No se puede ordenar un objeto de tipo {type(items).__name__}")

    return sorted(items, reverse=not ascending)


def remove_duplicates_from_list(items: list[str]) -> list[str]:
    """Elimina elementos duplicados preservando el orden original."""
    return list(dict.fromkeys(items))


def read_words_from_file(file_path: Path) -> list[str]:
    """Lee palabras de un archivo línea por línea omitiendo líneas vacías."""
    if not file_path.is_file():
        print(f"Aviso: El fichero '{file_path}' no existe. Usando lista por defecto.")
        return FALLBACK_WORDS.copy()

    with file_path.open("r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def parse_args() -> argparse.Namespace:
    """Configura y parsea los argumentos de línea de comandos."""
    parser = argparse.ArgumentParser(
        description="Lee palabras desde un fichero, elimina duplicados opcionalmente y las ordena."
    )
    parser.add_argument(
        "filename",
        nargs="?",
        default=DEFAULT_FILENAME,
        help=f"Nombre del fichero de palabras (por defecto: {DEFAULT_FILENAME})",
    )
    parser.add_argument(
        "-d",
        "--remove-duplicates",
        action="store_true",
        default=DEFAULT_DUPLICATES,
        help="Eliminar palabras duplicadas",
    )
    parser.add_argument(
        "--desc",
        action="store_false",
        dest="ascending",
        default=DEFAULT_ASCENDING,
        help="Ordenar de forma descendente (por defecto es ascendente)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    file_path = Path(args.filename)

    print(f"Se leerán las palabras del fichero: {file_path}")
    word_list = read_words_from_file(file_path)

    if args.remove_duplicates:
        word_list = remove_duplicates_from_list(word_list)

    sorted_words = sort_list(word_list, ascending=args.ascending)
    print(sorted_words)


if __name__ == "__main__":
    main()
