from cryptography.fernet import Fernet
from django.conf import settings

def encrypt_password(password):
    """Шифрует пароль"""
    f = Fernet(settings.ENCRYPTION_KEY)
    return f.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password):
    """Расшифровывает пароль"""
    f = Fernet(settings.ENCRYPTION_KEY)
    return f.decrypt(encrypted_password.encode()).decode()