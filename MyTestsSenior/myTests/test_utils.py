import pytest
import os
from unittest.mock import patch, mock_open
from myFunctions import utils

def test_calculate_average_positive_numbers():
    assert utils.calculate_average([1, 2, 3, 4, 5]) == 3.0

def test_calculate_average_negative_numbers():
    assert utils.calculate_average([-1, -2, -3]) == -2.0

def test_calculate_average_mixed_numbers():
    assert utils.calculate_average([-1, 0, 1]) == 0.0

def test_calculate_average_single_number():
    assert utils.calculate_average([10]) == 10.0

def test_calculate_average_empty_list_raises_error():
    with pytest.raises(ZeroDivisionError):
        utils.calculate_average([])

def test_is_prime_prime_number():
    assert utils.is_prime(7) is True

def test_is_prime_not_prime_number():
    assert utils.is_prime(9) is False

def test_is_prime_one():
    assert utils.is_prime(1) is False

def test_is_prime_two():
    assert utils.is_prime(2) is True 

def test_is_prime_zero():
    assert utils.is_prime(0) is False

def test_is_prime_negative_number():
    assert utils.is_prime(-5) is False

def test_is_prime_large_prime():
    assert utils.is_prime(97) is True

def test_is_prime_large_not_prime():
    assert utils.is_prime(100) is False

@patch("builtins.open", new_callable=mock_open, read_data="Conteúdo de teste do arquivo.")
def test_read_file_content_success(mock_file):
    content = utils.read_file_content("caminho/ficticio/arquivo.txt")
    mock_file.assert_called_once_with("caminho/ficticio/arquivo.txt", "r")
    assert content == "Conteúdo de teste do arquivo."

@patch("builtins.open", side_effect=FileNotFoundError)
def test_read_file_content_file_not_found_raises_error(mock_file):
    with pytest.raises(FileNotFoundError):
        utils.read_file_content("caminho/inexistente/arquivo.txt")

def test_count_word_occurrences_found():
    text = "Este é um teste, um teste de contagem."
    assert utils.count_word_occurrences(text, "teste") == 2

def test_count_word_occurrences_not_found():
    text = "Este é um texto sem a palavra."
    assert utils.count_word_occurrences(text, "inexistente") == 0

def test_count_word_occurrences_case_insensitive():
    text = "Banana banana BANANA"
    assert utils.count_word_occurrences(text, "banana") == 3

def test_count_word_occurrences_empty_text():
    assert utils.count_word_occurrences("", "palavra") == 0

def test_count_word_occurrences_empty_word():
    text = "Qualquer texto"
    assert utils.count_word_occurrences(text, "") == 0 

def test_count_word_occurrences_with_punctuation():
    text = "Hello, world! Hello there."
    assert utils.count_word_occurrences(text, "hello") == 2

def test_factorial_zero():
    assert utils.factorial(0) == 1

def test_factorial_positive_number():
    assert utils.factorial(5) == 120

def test_factorial_one():
    assert utils.factorial(1) == 1

def test_factorial_negative_number_raises_value_error():
    with pytest.raises(ValueError, match="Fatorial não é definido para números negativos."):
        utils.factorial(-1)

def test_reverse_string_normal():
    assert utils.reverse_string("hello") == "olleh"

def test_reverse_string_empty():
    assert utils.reverse_string("") == ""

def test_reverse_string_palindrome():
    assert utils.reverse_string("madam") == "madam"

def test_reverse_string_with_spaces():
    assert utils.reverse_string("hello world") == "dlrow olleh"

def test_reverse_string_numbers_and_symbols():
    assert utils.reverse_string("123!@#") == "#@!321"

@patch.dict(os.environ, {"TEST_ENV_VAR": "valor_teste"})
def test_get_environment_variable_exists():
    assert utils.get_environment_variable("TEST_ENV_VAR") == "valor_teste"

def test_get_environment_variable_not_exists_raises_key_error():
    with pytest.raises(KeyError):
        utils.get_environment_variable("NON_EXISTENT_VAR_123")

def test_divide_positive_numbers():
    assert utils.divide(10, 2) == 5.0

def test_divide_negative_numbers():
    assert utils.divide(-10, 2) == -5.0

def test_divide_by_one():
    assert utils.divide(7, 1) == 7.0

def test_divide_by_self():
    assert utils.divide(5, 5) == 1.0

def test_divide_by_zero_raises_error():
    with pytest.raises(ZeroDivisionError):
        utils.divide(10, 0)

def test_divide_floating_point_numbers():
    assert utils.divide(7.0, 2.0) == 3.5

def test_flatten_list_simple():
    nested_list = [[1, 2], [3, 4]]
    assert utils.flatten_list(nested_list) == [1, 2, 3, 4]

def test_flatten_list_empty_inner_lists():
    nested_list = [[], [1], []]
    assert utils.flatten_list(nested_list) == [1]

def test_flatten_list_empty_outer_list():
    nested_list = []
    assert utils.flatten_list(nested_list) == []

def test_flatten_list_single_inner_list():
    nested_list = [[1, 2, 3]]
    assert utils.flatten_list(nested_list) == [1, 2, 3]

def test_flatten_list_mixed_types():
    nested_list = [[1, "a"], [3.0, True]]
    assert utils.flatten_list(nested_list) == [1, "a", 3.0, True]

def test_flatten_list_with_none_values():
    nested_list = [[1, None], [2]]
    assert utils.flatten_list(nested_list) == [1, None, 2]

def test_authenticate_user_success():
    assert utils.authenticate_user("admin", "1234") is True

def test_authenticate_user_wrong_username():
    assert utils.authenticate_user("user", "1234") is False

def test_authenticate_user_wrong_password():
    assert utils.authenticate_user("admin", "wrong_password") is False

def test_authenticate_user_wrong_credentials():
    assert utils.authenticate_user("user", "wrong_password") is False

def test_authenticate_user_empty_credentials():
    assert utils.authenticate_user("", "") is False