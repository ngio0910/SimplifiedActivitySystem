# Simplified_Activity_System/urls.py
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('clubs.urls')), 
    path('', lambda request: redirect('accounts/login/'), name='home'),
]