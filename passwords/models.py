from django.db import models
from django.contrib.auth.models import User
from .utils import encrypt_password, decrypt_password


class Group(models.Model):
    """Группа записей"""
    name = models.CharField(max_length=100, verbose_name="Название группы")
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Группа"
        verbose_name_plural = "Группы"


class PasswordEntry(models.Model):
    """Запись с логином и паролем"""
    group = models.ForeignKey(Group, on_delete=models.CASCADE, verbose_name="Группа")
    title = models.CharField(max_length=200, verbose_name="Название сервиса/системы")
    username = models.CharField(max_length=200, verbose_name="Логин")
    _password = models.CharField(max_length=500, db_column='password', verbose_name="Пароль")
    url = models.CharField(max_length=500, blank=True, verbose_name="Ссылка")
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    is_deleted = models.BooleanField(default=False, verbose_name="Удалена")

    @property
    def password(self):
        """При обращении к password возвращает расшифрованный пароль"""
        return decrypt_password(self._password)

    @password.setter
    def password(self, value):
        """При присваивании password автоматически шифрует"""
        self._password = encrypt_password(value)

    def __str__(self):
        return f"{self.title} - {self.username}"

    class Meta:
        verbose_name = "Парольная запись"
        verbose_name_plural = "Парольные записи"