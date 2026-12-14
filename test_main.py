"""Pruebas unitarias de main.py. Ejecutar con: python3 -m unittest -v"""

import os
import tempfile
import unittest

from main import read_words, remove_duplicates_from_list, sort_list


class SortListTest(unittest.TestCase):
    def test_orden_ascendente(self):
        self.assertEqual(sort_list(["pera", "limón", "uva"]), ["limón", "pera", "uva"])

    def test_orden_descendente(self):
        self.assertEqual(sort_list([1, 3, 2], ascending=False), [3, 2, 1])

    def test_rechaza_datos_que_no_son_lista(self):
        with self.assertRaises(RuntimeError):
            sort_list("pera")


class RemoveDuplicatesTest(unittest.TestCase):
    def test_elimina_repetidos(self):
        self.assertEqual(sorted(remove_duplicates_from_list(["a", "b", "a"])), ["a", "b"])


class ReadWordsTest(unittest.TestCase):
    def test_ignora_lineas_vacias(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "words.txt")
            with open(path, "w", encoding="utf-8") as file:
                file.write("pera\n\n  limón  \n   \nuva\n")
            self.assertEqual(read_words(path), ["pera", "limón", "uva"])


if __name__ == "__main__":
    unittest.main()
