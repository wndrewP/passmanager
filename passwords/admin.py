from django.contrib import admin
from .models import Group, PasswordEntry
from .utils import decrypt_password


class PasswordEntryAdmin(admin.ModelAdmin):
    list_display = ['title', 'username', 'group', 'created_at']
    search_fields = ['title', 'username']
    list_filter = ['group']

    def save_model(self, request, obj, form, change):
        """При сохранении в админке пароль зашифруется автоматически"""
        if 'password' in form.changed_data:
            # Пароль уже зашифруется через setter
            pass
        super().save_model(request, obj, form, change)


admin.site.register(Group)
admin.site.register(PasswordEntry, PasswordEntryAdmin)