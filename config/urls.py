from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from core import views
urlpatterns = [
 path('admin/', admin.site.urls),
 path('accounts/login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
 path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
 path('', views.dashboard, name='dashboard'),
 path('enquiry/', views.public_enquiry, name='public_enquiry'),
 path('health/', views.health, name='health'),
]
