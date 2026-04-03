from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import PasswordEntry, Group
from .forms import PasswordEntryForm


@login_required
def password_list(request):
    # Получаем только те группы, в которых есть неудаленные записи
    groups = Group.objects.filter(passwordentry__is_deleted=False).distinct()

    # Для каждой группы получаем активные записи
    for group in groups:
        group.active_entries = group.passwordentry_set.filter(is_deleted=False)

    context = {
        'groups': groups,
    }
    return render(request, 'passwords/password_list.html', context)

@login_required
def password_add(request):
    """Функция для добавления новой записи"""
    if request.method == 'POST':
        form = PasswordEntryForm(request.POST)
        if form.is_valid():
            # Создаем новую запись
            entry = PasswordEntry(
                group=form.cleaned_data['group'],
                title=form.cleaned_data['title'],
                username=form.cleaned_data['username'],
                url=form.cleaned_data['url'],
                comment=form.cleaned_data['comment']
            )
            # Устанавливаем пароль (сработает setter и зашифрует)
            entry.password = form.cleaned_data['password']
            entry.save()
            return redirect('password_list')
    else:
        form = PasswordEntryForm()
    return render(request, 'passwords/password_add.html', {'form': form})

@login_required
def password_edit(request, entry_id):
    """Функция для редактирования записи"""
    entry = get_object_or_404(PasswordEntry, id=entry_id)

    if request.method == 'POST':
        form = PasswordEntryForm(request.POST, instance=entry)
        if form.is_valid():
            # Проверяем, был ли введен новый пароль
            if form.cleaned_data.get('password'):
                entry.password = form.cleaned_data['password']
            # Сохраняем остальные поля
            entry.group = form.cleaned_data['group']
            entry.title = form.cleaned_data['title']
            entry.username = form.cleaned_data['username']
            entry.url = form.cleaned_data['url']
            entry.comment = form.cleaned_data['comment']
            entry.save()
            return redirect('password_list')
    else:
        # Передаем текущие данные в форму
        form = PasswordEntryForm(initial={
            'group': entry.group,
            'title': entry.title,
            'username': entry.username,
            'url': entry.url,
            'comment': entry.comment,
        })

    return render(request, 'passwords/password_edit.html', {'form': form, 'entry': entry})

@login_required
def password_delete(request, entry_id):
    """Функция для мягкого удаления записи"""
    if request.method == 'POST':
        entry = get_object_or_404(PasswordEntry, id=entry_id)
        entry.is_deleted = True
        entry.save()
        return redirect('password_list')
    return redirect('password_list')