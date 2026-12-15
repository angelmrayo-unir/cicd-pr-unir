import os
import subprocess
import sys
import unittest

from main import is_ascending, sort_list

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_main(*args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, "main.py"] + list(args),
        cwd=BASE_DIR,
        env=env,
        stdout=subprocess.PIPE,
        encoding="utf-8",
    )


class TestOrder(unittest.TestCase):
    def test_sort_list_descending(self):
        self.assertEqual(sort_list(["b", "c", "a"], False), ["c", "b", "a"])

    def test_is_ascending(self):
        self.assertTrue(is_ascending("asc"))
        self.assertFalse(is_ascending("DESC"))

    def test_is_ascending_rejects_other_values(self):
        with self.assertRaises(ValueError):
            is_ascending("otro")


class TestCommandLine(unittest.TestCase):
    # El fichero no existe, por lo que main.py usa su lista por defecto.
    MISSING_FILE = "no_existe.txt"

    def test_two_arguments_keep_previous_behaviour(self):
        result = run_main(self.MISSING_FILE, "yes")
        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "['gryffindor', 'hufflepuff', 'ravenclaw', 'slytherin']",
            result.stdout,
        )

    def test_descending_order(self):
        result = run_main(self.MISSING_FILE, "yes", "desc")
        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "['slytherin', 'ravenclaw', 'hufflepuff', 'gryffindor']",
            result.stdout,
        )

    def test_invalid_order_exits_with_error(self):
        result = run_main(self.MISSING_FILE, "yes", "otro")
        self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    unittest.main()
