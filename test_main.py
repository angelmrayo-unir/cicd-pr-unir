import unittest

from main import remove_duplicates_from_list, sort_list


class TestWordList(unittest.TestCase):
    def test_sort_ascending(self):
        self.assertEqual(
            sort_list(["uva", "manzana", "pera"]),
            ["manzana", "pera", "uva"],
        )

    def test_sort_descending(self):
        self.assertEqual(
            sort_list(["uva", "manzana", "pera"], ascending=False),
            ["uva", "pera", "manzana"],
        )

    def test_remove_duplicates(self):
        self.assertCountEqual(
            remove_duplicates_from_list(["uva", "pera", "uva"]),
            ["uva", "pera"],
        )
