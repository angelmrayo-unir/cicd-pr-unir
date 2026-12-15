"""
Pruebas unitarias de main.py.

Solo utilizan la biblioteca estándar y son compatibles con Python 3.6,
la versión de la imagen que emplea el Makefile.

Ejecución: python3 -m unittest -v
"""

import ast
import os
import subprocess
import sys
import unittest

from main import remove_duplicates_from_list, sort_list

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_FILE = "words.txt"


def read_sample_words():
    with open(os.path.join(BASE_DIR, SAMPLE_FILE), encoding="utf-8") as file:
        return [line.strip() for line in file]


class SortListTest(unittest.TestCase):
    def test_ordena_de_forma_ascendente_por_defecto(self):
        self.assertEqual(
            sort_list(["git", "docker", "merge"]), ["docker", "git", "merge"]
        )

    def test_ordena_de_forma_descendente(self):
        self.assertEqual(
            sort_list(["git", "docker", "merge"], ascending=False),
            ["merge", "git", "docker"],
        )

    def test_rechaza_valores_que_no_son_listas(self):
        with self.assertRaises(RuntimeError):
            sort_list(("git", "docker"))


class RemoveDuplicatesTest(unittest.TestCase):
    def test_elimina_palabras_repetidas(self):
        result = remove_duplicates_from_list(["git", "merge", "git"])
        self.assertEqual(sorted(result), ["git", "merge"])

    def test_conserva_una_lista_sin_repetidos(self):
        words = ["docker", "git", "merge"]
        self.assertEqual(sorted(remove_duplicates_from_list(words)), words)


class SampleFileTest(unittest.TestCase):
    def run_main(self, dup):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        output = subprocess.run(
            [sys.executable, "main.py", SAMPLE_FILE, dup],
            cwd=BASE_DIR,
            env=env,
            stdout=subprocess.PIPE,
            encoding="utf-8",
            check=True,
        ).stdout
        # main.py imprime la lista resultante en la última línea
        return ast.literal_eval(output.strip().splitlines()[-1])

    def test_el_fichero_de_ejemplo_contiene_repetidos(self):
        words = read_sample_words()
        self.assertGreater(len(words), len(set(words)))

    def test_main_ordena_el_fichero_sin_eliminar_repetidos(self):
        self.assertEqual(self.run_main("no"), sorted(read_sample_words()))

    def test_main_ordena_el_fichero_eliminando_repetidos(self):
        self.assertEqual(self.run_main("yes"), sorted(set(read_sample_words())))


if __name__ == "__main__":
    unittest.main()
