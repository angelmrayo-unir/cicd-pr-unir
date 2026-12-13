"""
License: Apache
Organization: UNIR
"""

import os


DEFAULT_DUPLICATES = False


def sort_list(items, ascending=True):
    if not isinstance(items, list):
        raise RuntimeError(f"No puede ordenar {type(items)}")

    return sorted(items, reverse=(not ascending))


def remove_duplicates_from_list(items):
    return list(set(items))


def mostrar_bienvenida():
    print("=" * 60)
    print("📚  ORDENADOR DE PALABRAS")
    print("=" * 60)
    print("Este programa lee un archivo de texto,")
    print("ordena las palabras y opcionalmente elimina duplicados.")
    print("=" * 60)
    print()


if __name__ == "__main__":

    mostrar_bienvenida()

    # Solicitar ruta del archivo
    filename = input("📂 Ingrese la ruta del fichero: ").strip()

    # Solicitar eliminación de duplicados
    respuesta = input(
        "🔄 ¿Desea eliminar palabras duplicadas? (s/n): "
    ).strip().lower()

    remove_duplicates = respuesta in ["s", "si", "sí", "y", "yes"]

    print("\n⏳ Procesando información...")
    print(f"📄 Archivo seleccionado: {filename}")

    if os.path.isfile(filename):

        word_list = []

        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    palabra = line.strip()

                    if palabra:
                        word_list.append(palabra)

            print(f"✅ Se han cargado {len(word_list)} palabras.")

        except Exception as e:
            print(f"❌ Error al leer el archivo: {e}")
            exit(1)

    else:
        print("⚠️ El fichero no existe.")
        print("🎁 Se utilizará una lista de ejemplo.\n")

        word_list = [
            "ravenclaw",
            "gryffindor",
            "slytherin",
            "hufflepuff",
            "gryffindor",
        ]

    if remove_duplicates:
        print("🧹 Eliminando duplicados...")
        word_list = remove_duplicates_from_list(word_list)

    sorted_words = sort_list(word_list)

    print("\n" + "=" * 60)
    print("✨ RESULTADO")
    print("=" * 60)

    for index, word in enumerate(sorted_words, start=1):
        print(f"{index:02d}. {word}")

    print("=" * 60)
    print(f"✅ Total de palabras: {len(sorted_words)}")
    print("🎉 Proceso finalizado correctamente.")