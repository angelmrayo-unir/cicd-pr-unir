import unittest

from main import remove_duplicates_from_list, sort_list


class TestListaDePalabras(unittest.TestCase):
    def test_orden_ascendente_conserva_duplicados(self):
        palabras = ["pera", "uva", "pera", "limón"]
        self.assertEqual(sort_list(palabras), ["limón", "pera", "pera", "uva"])

    def test_orden_descendente(self):
        palabras = ["pera", "uva", "limón"]
        self.assertEqual(sort_list(palabras, ascending=False), ["uva", "pera", "limón"])

    def test_elimina_duplicados_sin_exigir_orden(self):
        palabras = ["pera", "uva", "pera", "uva"]
        self.assertCountEqual(remove_duplicates_from_list(palabras), ["pera", "uva"])

    def test_lista_vacia(self):
        self.assertEqual(remove_duplicates_from_list([]), [])
        self.assertEqual(sort_list([]), [])


if __name__ == "__main__":
    unittest.main()
