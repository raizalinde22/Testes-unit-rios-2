import math
import os
import string 

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    return sum(numbers) / len(numbers)

def is_prime(n):
    """Verifica se um número é primo."""
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def read_file_content(path):
    """Lê o conteúdo de um arquivo."""
    with open(path, "r") as f:
        return f.read()

def count_word_occurrences(text, word):
    """Conta as ocorrências de uma palavra em um texto (case-insensitive), ignorando pontuação.
    Esta versão corrige o problema com pontuação.
    """
    lower_text = text.lower()
    
    translator = str.maketrans('', '', string.punctuation)
    
    text_without_punctuation = lower_text.translate(translator)
    
    return text_without_punctuation.split().count(word.lower())

def factorial(n):
    """Calcula o fatorial de um número."""
    if n == 0:
        return 1
    if n < 0:
        raise ValueError("Fatorial não é definido para números negativos.")
    return n * factorial(n - 1)

def reverse_string(s):
    """Inverte uma string."""
    return s[::-1]

def get_environment_variable(var_name):
    """Obtém o valor de uma variável de ambiente."""
    return os.environ[var_name]

def divide(a, b):
    """Divide dois números."""
    return a / b

def flatten_list(nested_list):
    """Achata uma lista aninhada em uma lista simples (apenas um nível)."""
    return [item for sublist in nested_list for item in sublist]

def authenticate_user(username, password):
    """Autentica um usuário com credenciais fixas."""
    return username == "admin" and password == "1234"