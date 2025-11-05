import random
import string
import json
import os

# Файл для сохранения данных
DATA_FILE = 'passwords.json'

def load_data():
    """Загрузка данных из файла"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            return {}
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
        return {}

def save_data(data):
    """Сохранение данных в файл"""
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")
        return False

def generate_password(length=16, use_letters=True, use_digits=True, use_symbols=True):
    """Генерация пароля с настройками"""
    characters = ''
    
    if use_letters:
        characters += string.ascii_letters  # буквы (a-zA-Z)
    if use_digits:
        characters += string.digits  # цифры (0-9)
    if use_symbols:
        characters += '!@#$%^&*()_+-=[]{}|;:,.<>?'  # специальные символы
    
    # Если ни один тип символов не выбран, используем все
    if not characters:
        characters = string.ascii_letters + string.digits + '!@#$%^&*()_+-=[]{}|;:,.<>?'
    
    # Генерация пароля
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def get_password_settings():
    """Получение настроек пароля от пользователя"""
    print("\nНастройки пароля:")
    
    try:
        length = int(input("Длина пароля (по умолчанию 16): ") or 16)
    except ValueError:
        length = 16
        print("Используется длина по умолчанию: 16")
    
    use_letters = input("Использовать буквы? (y/n, по умолчанию y): ").lower() != 'n'
    use_digits = input("Использовать цифры? (y/n, по умолчанию y): ").lower() != 'n'
    use_symbols = input("Использовать специальные символы? (y/n, по умолчанию y): ").lower() != 'n'
    
    return length, use_letters, use_digits, use_symbols

def main():
    """Основная функция программы"""
    # Загрузка существующих данных
    data = load_data()
    
    print("=" * 50)
    print("ГЕНЕРАТОР ПАРОЛЕЙ")
    print("=" * 50)
    
    # Ввод логина
    login = input("Введите логин: ").strip()
    if not login:
        print("Логин не может быть пустым!")
        return
    
    # Проверка, существует ли уже такой логин
    if login in data:
        print(f"Логин '{login}' уже существует!")
        choice = input("Перезаписать? (y/n): ").lower()
        if choice != 'y':
            print("Операция отменена.")
            return
    
    # Получение настроек пароля
    length, use_letters, use_digits, use_symbols = get_password_settings()
    
    # Генерация пароля
    password = generate_password(length, use_letters, use_digits, use_symbols)
    
    # Сохранение данных
    data[login] = {
        'password': password,
        'length': length,
        'settings': {
            'letters': use_letters,
            'digits': use_digits,
            'symbols': use_symbols
        },
        'created_at': json.datetime.now().isoformat() if hasattr(json, 'datetime') else None
    }
    
    if save_data(data):
        # Вывод результата
        print("\n" + "=" * 50)
        print(f"Логин: {login}")
        print(f"Пароль: {password}")
        print(f"Длина: {length} символов")
        print("Настройки:", end=" ")
        settings = []
        if use_letters:
            settings.append("буквы")
        if use_digits:
            settings.append("цифры")
        if use_symbols:
            settings.append("символы")
        print(", ".join(settings))
        print("=" * 50)
        print(f"Данные сохранены в файл: {DATA_FILE}")
    else:
        print("Ошибка при сохранении данных!")

def show_saved_passwords():
    """Показать все сохраненные логины и пароли"""
    data = load_data()
    
    if not data:
        print("Сохраненных паролей нет.")
        return
    
    print("\n" + "=" * 60)
    print("СОХРАНЕННЫЕ ПАРОЛИ")
    print("=" * 60)
    
    for login, info in data.items():
        print(f"Логин: {login}")
        print(f"Пароль: {info['password']}")
        print(f"Длина: {info['length']} символов")
        if 'settings' in info:
            settings = []
            if info['settings'].get('letters', True):
                settings.append("буквы")
            if info['settings'].get('digits', True):
                settings.append("цифры")
            if info['settings'].get('symbols', True):
                settings.append("символы")
            print(f"Настройки: {', '.join(settings)}")
        print("-" * 40)

if __name__ == "__main__":
    while True:
        print("\n" + "=" * 40)
        print("ГЕНЕРАТОР ПАРОЛЕЙ - МЕНЮ")
        print("=" * 40)
        print("1. Сгенерировать новый пароль")
        print("2. Показать все сохраненные пароли")
        print("3. Выход")
        print("-" * 40)
        
        choice = input("Выберите действие (1-3): ").strip()
        
        if choice == '1':
            main()
        elif choice == '2':
            show_saved_passwords()
        elif choice == '3':
            print("До свидания!")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")