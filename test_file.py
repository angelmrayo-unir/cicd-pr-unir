import unittest

from main import build_word_insights, remove_duplicates_from_list, sort_list


class TestWordUtilities(unittest.TestCase):
	def test_sort_list_ascending(self):
		self.assertEqual(sort_list(["c", "a", "b"]), ["a", "b", "c"])

	def test_sort_list_raises_with_invalid_input(self):
		with self.assertRaises(RuntimeError):
			sort_list("no-es-una-lista")

	def test_remove_duplicates_keeps_order(self):
		words = ["hola", "mundo", "hola", "python"]
		self.assertEqual(remove_duplicates_from_list(words), ["hola", "mundo", "python"])

	def test_build_word_insights_detects_anagrams_and_palindromes(self):
		words = ["Roma", "amor", "Radar", "python", "thonpy"]
		insights = build_word_insights(words)

		self.assertEqual(insights.total_words, 5)
		self.assertEqual(insights.unique_words, 5)
		self.assertIn("radar", insights.palindromes)
		self.assertIn(["amor", "roma"], insights.anagram_groups)
		self.assertIn(["python", "thonpy"], insights.anagram_groups)


if __name__ == "__main__":
	unittest.main()
