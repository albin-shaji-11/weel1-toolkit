from week1_toolkit.textstats import word_count


def test_textstats_default():
    assert word_count("Hello, world!") == 2


def test_textstats_empty_string():
    assert word_count("") == 0


def test_textstats_multiple_spaces():
    assert word_count("Hello,   world!") == 2


def test_textstats_newlines():
    assert word_count("Hello,\nworld!") == 2


def test_textstats_tabs():
    assert word_count("Hello,\tworld!") == 2


def test_textstats_punctuation():
    assert word_count("Hello, world! This is a test.") == 6


def test_textstats_numbers():
    assert word_count("There are 2 apples and 3 oranges.") == 7


def test_textstats_special_characters():
    assert word_count("Hello, @world! #Python") == 3


def test_textstats_unicode():
    assert word_count("Hello, 世界!") == 2
