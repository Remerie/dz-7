from datetime import datetime
from unittest.mock import patch

import pytest
import requests

import text_utils


@pytest.mark.parametrize("text, expected", [
    ("топот", True),
    ("А роза упала на лапу Азора!", True),
    ("Python", False),
    ("", True),
    ("ТоПоТ", True),
])
def test_palindrome(text, expected):
    assert text_utils.is_palindrome(text) is expected


def test_word_count_repeats():
    assert text_utils.word_count("кот кот собака") == {"кот": 2, "собака": 1}


def test_word_count_case():
    assert text_utils.word_count("Кот кот КОТ") == {"кот": 3}


def test_word_count_punctuation():
    assert text_utils.word_count("кот, кот! ? собака.") == {"кот": 2, "собака": 1}


def test_word_count_empty():
    assert text_utils.word_count("") == {}


def test_word_count_invalid_type():
    with pytest.raises(TypeError, match="Ожидается строка"):
        text_utils.word_count(123)


def test_word_count_sample(sample_text):
    counts = text_utils.word_count(sample_text)
    assert counts["python"] == 2
    assert counts["тесты"] == 2


def test_palindrome_sample(sample_text):
    assert text_utils.is_palindrome(sample_text) is False


@pytest.mark.parametrize("hour, expected", [
    (9, "Доброе утро"),
    (12, "Добрый день"),
    (18, "Добрый вечер"),
])
def test_greeting(hour, expected):
    with patch("text_utils.datetime") as mock_datetime:
        mock_datetime.now.return_value = datetime(2026, 1, 1, hour)
        assert text_utils.greeting() == expected
        mock_datetime.now.assert_called_once_with()


@patch("text_utils.requests.get")
def test_get_quote_success(mock_get):
    response = mock_get.return_value
    response.json.return_value = {"text": "Знание — сила."}

    assert text_utils.get_quote() == "Знание — сила."

    mock_get.assert_called_once_with("https://api.example.com/quote")
    response.raise_for_status.assert_called_once_with()
    response.json.assert_called_once_with()


@patch("text_utils.requests.get")
def test_get_quote_error(mock_get):
    response = mock_get.return_value
    response.raise_for_status.side_effect = requests.HTTPError("HTTP 500")

    with pytest.raises(requests.HTTPError, match="HTTP 500"):
        text_utils.get_quote()

    mock_get.assert_called_once_with("https://api.example.com/quote")
    response.raise_for_status.assert_called_once_with()
    response.json.assert_not_called()


@pytest.mark.parametrize("text, expected", [
    ("hello world", "Hello World"),
    ("пРИВЕТ мИР", "Привет Мир"),
    ("", ""),
])
def test_capitalize_words(text, expected):
    assert text_utils.capitalize_words(text) == expected
