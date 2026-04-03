from cryptography.fernet import Fernet

# Генерируем новый ключ
key = Fernet.generate_key()

# Выводим ключ на экран
print("\n" + "="*50)
print("Генерируем новый ключ шифрования AES-128:")
print("="*50)
print(key.decode())
print("="*50)
print("\nСкопируйте эту строку и вставьте в файл .env в переменную ENCRYPTION_KEY")