import unittest

from main import sort_list, remove_duplicates_from_list


class TestSortList(unittest.TestCase):

    def test_ascending(self):
        self.assertEqual(
            sort_list(["pera", "manzana", "naranja"]),
            ["manzana", "naranja", "pera"]
        )

    def test_descending(self):
        self.assertEqual(
            sort_list(
                ["pera", "manzana", "naranja"],
                ascending=False
            ),
            ["pera", "naranja", "manzana"]
        )

    def test_empty_list(self):
        self.assertEqual(sort_list([]), [])

    def test_preserves_duplicates(self):
        self.assertEqual(
            sort_list(["pera", "manzana", "pera"]),
            ["manzana", "pera", "pera"]
        )

    def test_does_not_modify_original(self):
        items = ["pera", "manzana"]
        sort_list(items)
        self.assertEqual(items, ["pera", "manzana"])

    def test_invalid_input(self):
        with self.assertRaises(RuntimeError):
            sort_list("pera")


class TestRemoveDuplicates(unittest.TestCase):

    def test_removes_duplicates(self):
        self.assertCountEqual(
            remove_duplicates_from_list(
                ["pera", "manzana", "pera"]
            ),
            ["pera", "manzana"]
        )

    def test_unique_elements(self):
        self.assertCountEqual(
            remove_duplicates_from_list(
                ["pera", "manzana"]
            ),
            ["pera", "manzana"]
        )

    def test_empty_list(self):
        self.assertEqual(
            remove_duplicates_from_list([]),
            []
        )


if __name__ == "__main__":
    unittest.main()
