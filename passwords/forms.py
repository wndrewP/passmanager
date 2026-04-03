from django import forms
from .models import PasswordEntry, Group

class PasswordEntryForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(render_value=False),
        label="Пароль",
        required=False  # Пароль необязательный при редактировании
    )

    class Meta:
        model = PasswordEntry
        fields = ['group', 'title', 'username', 'password', 'url', 'comment']
        widgets = {
            'title': forms.TextInput(attrs={'maxlength': 100}),
            'username': forms.TextInput(attrs={'maxlength': 100}),
            'url': forms.TextInput(attrs={'maxlength': 200}),
            'comment': forms.Textarea(attrs={'rows': 3, 'maxlength': 200}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Если редактируем существующую запись
            self.fields['password'].help_text = "Оставьте пустым, чтобы не менять пароль"

    """Перенесли логику в views: def password_edit"""
    """def save(self, commit=True):
        # Переопределяем save, чтобы правильно обработать пароль
        instance = super().save(commit=False)
        instance.password = self.cleaned_data['password']  # Здесь сработает setter
        if commit:
            instance.save()
        return instance"""