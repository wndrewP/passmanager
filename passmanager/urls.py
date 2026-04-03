from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from passwords import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='passwords/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
    path('', views.password_list, name='password_list'),
    path('add/', views.password_add, name='password_add'),
    path('edit/<int:entry_id>/', views.password_edit, name='password_edit'),
    path('delete/<int:entry_id>/', views.password_delete, name='password_delete'),
]