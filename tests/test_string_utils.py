import pytest
from src.string_utils import StringUtils

def test_reverse():
    assert StringUtils().reverse("hello") == "olleh"

def test_is_palindrome():
    assert StringUtils().is_palindrome("Madam")

def test_not_palindrome():
    assert not StringUtils().is_palindrome("hello")

def test_count_words():
    assert StringUtils().count_words("Hello World") == 2

@pytest.mark.parametrize("text,char,expected", [
    ("hello", "l", 2),
    ("banana", "a", 3),
    ("hello", "z", 0)
])
def test_count_character(text, char, expected):
    assert StringUtils().count_character(text, char) == expected

def test_empty_string():
    assert StringUtils().reverse("") == ""

def test_empty_words():
    assert StringUtils().count_words("") == 0

def test_whitespace():
    assert StringUtils().count_words("   ") == 0

def test_palindrome_punctuation():
    assert StringUtils().is_palindrome(
        "A man, a plan, a canal: Panama!"
    )

def test_special_character():
    assert StringUtils().count_character("a@b@c", "@") == 2
