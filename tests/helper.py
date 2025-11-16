import random
import string


first_names = ["Алексей", "Мария", "Дмитрий", "Анна", "Иван", "Елена", "Артём", "Ольга", "Максим", "Татьяна"]
last_names = ["Смирнов", "Волкова", "Петров", "Соколова", "Морозов", "Лебедева", "Кузнецов", "Новикова", "Попов", "Фёдорова"]

def generate_random_name():
    """Генерирует случайное имя из списка"""
    return random.choice(first_names)

def generate_random_surname():
    """Генерирует случайную фамилию из списка"""
    return random.choice(last_names)

def generate_random_digits():
    """Генерирует 3 случайные цифры"""
    return str(random.randint(100, 999))

def generate_random_password():
    """Генерирует случайный пароль из 6 букв/цифр"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(6))

def generate_registration_data():
    """
    Генерирует уникальные данные для регистрации:
    - Имя
    - Email в формате: имя_фамилия_цифры@домен
    - Пароль
    """
    name = generate_random_name()
    surname = generate_random_surname()
    digits = generate_random_digits()

    email = f"{name.lower()}_{surname.lower()}_{digits}@yandex.ru"
    password = generate_random_password()

    return name, email, password