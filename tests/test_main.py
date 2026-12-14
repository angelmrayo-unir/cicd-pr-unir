import pytest

import main


def test_sort_list_ascending():
    assert main.sort_list(["b", "c", "a"]) == ["a", "b", "c"]


def test_sort_list_descending():
    assert main.sort_list(["b", "c", "a"], ascending=False) == ["c", "b", "a"]


def test_sort_list_rejects_non_list():
    with pytest.raises(TypeError):
        main.sort_list("abc")


def test_remove_duplicates_keeps_first_occurrence_order():
    assert main.remove_duplicates_from_list(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_read_words_ignores_blank_lines_and_spaces(tmp_path):
    words_file = tmp_path / "words.txt"
    words_file.write_text("  zeta \n\nalfa\n\n", encoding="utf-8")
    assert main.read_words(words_file) == ["zeta", "alfa"]


def test_main_removes_duplicates_and_sorts(tmp_path, capsys):
    words_file = tmp_path / "words.txt"
    words_file.write_text("b\na\nb\n", encoding="utf-8")
    assert main.main([str(words_file), "yes"]) == 0
    assert capsys.readouterr().out.splitlines()[-1] == "['a', 'b']"


def test_main_keeps_duplicates_and_sorts_descending(tmp_path, capsys):
    words_file = tmp_path / "words.txt"
    words_file.write_text("b\na\nb\n", encoding="utf-8")
    main.main([str(words_file), "NO", "--desc"])
    assert capsys.readouterr().out.splitlines()[-1] == "['b', 'b', 'a']"


def test_main_falls_back_to_default_words_when_file_missing(tmp_path, capsys):
    main.main([str(tmp_path / "no-existe.txt"), "yes"])
    captured = capsys.readouterr()
    assert "no existe" in captured.err
    assert captured.out.splitlines()[-1] == str(sorted(main.FALLBACK_WORDS))


def test_main_rejects_invalid_dup_value(capsys):
    with pytest.raises(SystemExit) as exc:
        main.main(["words.txt", "quizas"])
    assert exc.value.code == 2
